#!/usr/bin/env python3
"""
build_view.py — render a filtered chronology / docket view from a case's tagged
Markdown files (02-chronology.md, 07-procedural-history.md) into a self-contained
HTML page based on view-template.html.

The Markdown files stay the source of truth. This script only reads them.

Usage (typical):
  python3 build_view.py --case-dir "<BartleBot folder>/Smith-v-Acme" --out /tmp/acme-view.html \
      --dataset docket --categories settlement,scheduling --title "Prime — settlement docket"

  python3 build_view.py --case-dir DIR --out FILE --dataset chron --issues release-scope --witnesses smith

  python3 build_view.py --chron 02-chronology.md --docket 07-procedural-history.md --out FILE

Filters given on the command line become the view's *preset* — applied on open,
loosenable in the page. Nothing is dropped from the data, so the reader can widen
the view without regenerating.

Exit status 2 = a requested slug/category is not present in the source file
(the JSON on stdout says which). Do not fuzzy-match; report it to the user.
"""
import argparse, datetime, json, os, re, sys

CATS = ["pleading","dispositive","class-cert","discovery","discovery-motion","settlement",
        "scheduling","venue","trial","appeal","admin"]

# ---------- markdown table parsing ----------

def split_row(line):
    """Split a markdown table row on unescaped pipes. Pipes inside backticks are kept."""
    cells, buf, in_code, i = [], "", False, 0
    while i < len(line):
        ch = line[i]
        if ch == "`":
            in_code = not in_code
        if ch == "\\" and i + 1 < len(line) and line[i+1] == "|":
            buf += "|"; i += 2; continue
        if ch == "|" and not in_code:
            cells.append(buf.strip()); buf = ""
        else:
            buf += ch
        i += 1
    cells.append(buf.strip())
    # leading/trailing pipe produce empty first/last cells
    if cells and cells[0] == "": cells = cells[1:]
    if cells and cells[-1] == "": cells = cells[:-1]
    return cells

def find_table(text, heading_re):
    """Return (header_cells, rows) for the first table after a heading matching heading_re."""
    lines = text.splitlines()
    start = None
    for i, l in enumerate(lines):
        if re.match(heading_re, l):
            start = i; break
    if start is None:
        return None, []
    header, rows = None, []
    for l in lines[start+1:]:
        if re.match(r"^#{1,6}\s", l) and header is not None:
            break
        if re.match(r"^#{1,6}\s", l):  # a sub-heading before the table — keep looking
            continue
        s = l.strip()
        if not s.startswith("|"):
            if header is not None and s == "":
                continue
            if header is not None:
                break  # table ended (notes, blockquotes, etc.)
            continue
        cells = split_row(s)
        if header is None:
            header = [c.lower() for c in cells]; continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
            continue  # separator row
        rows.append(cells)
    return header, rows

def tags(cell):
    cell = (cell or "").strip()
    if cell in ("", "—", "-", "–", "n/a", "N/A"):
        return []
    return [t.strip().strip("`").lower() for t in cell.split(";") if t.strip()]

HOT_RE = re.compile(r"\*\*\[HOT\]\*\*\s*|\[HOT\]\s*")

def unhot(*cells):
    """(hot, cleaned cells): a row is hot when any cell carries the [HOT] marker;
    the marker is removed from every cell, because the page shows a badge."""
    hot = any(HOT_RE.search(c or "") for c in cells)
    return hot, [HOT_RE.sub("", c or "").strip() for c in cells]

_MD_LINK_RE = re.compile(r"\[\[[^\]]*\]\]|\[[^\]]*\]\([^)]*\)")
_SOURCE_PAREN_RE = re.compile(
    r"^\(\s*(?:see\s+|source:?\s+|per\s+)?(?:ECF|Dkt|Doc|Docket|D\.E\.|R\.|Ex\.|Exh\.|Exhibit|Compl|FAC|SAC|TAC|Order|Notice)\b", re.I)

def clean_header_value(v):
    """A header field as it should print: no Markdown links, and no trailing
    source parenthetical. Case files cite a source after the value, often with a
    relative link (protocols, links): "N.D. Cal. (ECF 307 at 1 [docket/x.pdf](docket/x.pdf))"."""
    v = _MD_LINK_RE.sub("\x00", v or "")
    while True:
        m = re.search(r"\s*(\([^()]*\))\s*$", v)
        if not m or not ("\x00" in m.group(1) or _SOURCE_PAREN_RE.match(m.group(1))):
            break
        v = v[:m.start()]
    v = v.replace("\x00", "")
    return re.sub(r"\s{2,}", " ", v).strip().rstrip(",;").strip()

DKT_RE = re.compile(r"\b(?:Dkt\.?|ECF|Doc\.?)\s*(?:No\.?)?\s*#?\s*(\d+(?:-\d+)?)", re.I)

def parse_legend(text):
    """Tag Legend: two small tables under '## Tag Legend' (issue slug / witness slug)."""
    out = {"issues": {}, "witnesses": {}}
    m = re.search(r"^##\s+Tag Legend.*?$(.*?)^##\s", text, re.M | re.S)
    if not m:
        return out
    block = m.group(1)
    current = None
    for l in block.splitlines():
        s = l.strip()
        if not s.startswith("|"):
            continue
        cells = split_row(s)
        low = [c.lower() for c in cells]
        if any("issue slug" in c for c in low):
            current = "issues"; continue
        if any("witness slug" in c for c in low):
            current = "witnesses"; continue
        if all(re.fullmatch(r":?-{2,}:?", c) for c in cells) or current is None:
            continue
        if len(cells) >= 2 and not cells[0].startswith("["):
            slug = cells[0].strip("`").lower()
            out[current][slug] = {"label": slug, "desc": cells[1]}
    return out

def parse_chron(text):
    header, rows = find_table(text, r"^##\s+Timeline")
    if header is None:
        return [], False
    idx = {name: i for i, name in enumerate(header)}
    tagged = "issues" in idx or "witnesses" in idx
    out = []
    for r in rows:
        g = lambda k: r[idx[k]] if k in idx and idx[k] < len(r) else ""
        # strip the marker first: an event that begins "[HOT]" is not a placeholder row
        hot, (ev, sig, src) = unhot(g("event"), g("significance"), g("source"))
        if not ev.strip() or ev.strip()[0] == "[" or g("date").strip()[:1] == "[":
            continue  # template placeholder row
        out.append({
            "date": g("date"),
            "event": ev,
            "significance": sig,
            "source": src,
            "issues": tags(g("issues")),
            "witnesses": tags(g("witnesses")),
            "hot": hot,
        })
    return out, tagged

def party_group(raw):
    """Collapse free-text Filed By values ('Court (Dept. 7)', 'Plaintiffs (Class Counsel)') to a filter key."""
    r = (raw or "").strip().lower()
    if not r: return ""
    if r.startswith("court") or "hon." in r or "judge" in r or "clerk" in r: return "Court"
    if r.startswith("joint") or r.startswith("parties") or r.startswith("stipulat"): return "Joint"
    if r.startswith("plaintiff"): return "Plaintiffs"
    if r.startswith("defendant"): return "Defendants"
    return raw.strip()

def _is_docket_header(header):
    """A docket table has a date column and a docket-entry column. Other tables
    under the heading (e.g., a Category vocabulary table) are skipped."""
    return header is not None and "date" in header and ("docket entry" in header or "entry" in header)

def _table_blocks(lines):
    """Split lines into markdown tables: yield (header_cells_lower, rows).
    Blank lines inside a table are tolerated, but a blank line followed by a new
    header row (a row followed by a separator row) starts a new table, so two
    adjacent tables are never merged."""
    sep = lambda cells: bool(cells) and all(re.fullmatch(r":?-{2,}:?", c) for c in cells)
    blocks, header, rows, gap = [], None, [], False
    n = len(lines)
    for k, l in enumerate(lines):
        s_ = l.strip()
        if not s_.startswith("|"):
            if header is not None and s_ == "":
                gap = True; continue
            if header is not None:
                blocks.append((header, rows)); header, rows = None, []
            gap = False
            continue
        cells = split_row(s_)
        nxt = next((lines[j].strip() for j in range(k+1, n) if lines[j].strip()), "")
        starts_new = nxt.startswith("|") and sep(split_row(nxt)) and not sep(cells)
        if header is None or (gap and starts_new):
            if header is not None:
                blocks.append((header, rows))
            header, rows, gap = [c.lower() for c in cells], [], False
            continue
        gap = False
        if sep(cells): continue
        rows.append(cells)
    if header is not None:
        blocks.append((header, rows))
    return blocks

def _docket_tables(text):
    """Yield (forum_label, header, rows) for the docket table that follows each
    heading containing 'Docket Summary' at any level. Tables under the heading
    without a date and a docket-entry column are skipped and scanning continues
    to the next table under the same heading. forum_label is the nearest
    preceding H2 heading (used only when the file has more than one table)."""
    lines = text.splitlines()
    idxs = [i for i, l in enumerate(lines) if re.match(r"^#{2,4}\s+.*Docket Summary", l)]
    out = []
    for i in idxs:
        level = len(re.match(r"^(#+)", lines[i]).group(1))
        h2 = ""
        for j in range(i, -1, -1):
            m = re.match(r"^##\s+(.*)$", lines[j])
            if m and "Docket Summary" not in m.group(1):
                h2 = m.group(1).strip(); break
        # the section runs to the next heading of the same or higher level
        sect = []
        for l in lines[i+1:]:
            m = re.match(r"^(#{1,6})\s", l)
            if m and len(m.group(1)) <= level: break
            sect.append(l)
        # a sub-heading ends a table; split on headings, then find tables
        chunks, cur = [], []
        for l in sect:
            if re.match(r"^#{1,6}\s", l):
                chunks.append(cur); cur = []
            else:
                cur.append(l)
        chunks.append(cur)
        for chunk in chunks:
            hit = next(((h, r) for h, r in _table_blocks(chunk) if _is_docket_header(h)), None)
            if hit:
                out.append((h2, hit[0], hit[1])); break
    return out

def docket_warning(text, docket_rows):
    """Warn when a Docket Summary heading yields no rows although the file has a
    table with date and docket-entry columns (likely a parsing problem)."""
    if docket_rows:
        return None
    if not re.search(r"^#{2,4}\s+.*Docket Summary", text, re.M):
        return None
    for h, rows in _table_blocks(text.splitlines()):
        if not _is_docket_header(h):
            continue
        idx = {name: i for i, name in enumerate(h)}
        def real(r):
            g = lambda k: r[idx[k]].strip() if k in idx and idx[k] < len(r) else ""
            e, d = g("docket entry") or g("entry"), g("date")
            return bool(e) and e[0] not in "{[" and d[:1] != "["
        if any(real(r) for r in rows):
            return ("07-procedural-history.md: Docket Summary yielded no docket rows, but the file has "
                    "a table with Date and Docket Entry columns; check the table layout")
    return None

def parse_docket(text):
    tables = _docket_tables(text)
    if not tables:
        return [], False
    multi = len(tables) > 1
    tagged = all("category" in h for _, h, _ in tables)
    out = []
    for forum, header, rows in tables:
        idx = {name: i for i, name in enumerate(header)}
        for r in rows:
            g = lambda k: r[idx[k]] if k in idx and idx[k] < len(r) else ""
            entry = g("docket entry") or g("entry") or g("description") or g("title")
            # strip the marker first: an entry that begins "[HOT]" is not a placeholder row
            hot, (entry, sig, fb) = unhot(entry, g("significance"), g("filed by"))
            if not entry.strip() or entry.strip()[0] in "{[" or g("date").strip()[:1] in "[":
                continue  # placeholder / template rows
            cats = tags(g("category"))
            dkt = g("dkt.") or g("dkt") or g("docket no.") or g("docket no") or g("doc. no.") or g("doc no.") or g("ecf") or ""
            if not dkt or dkt.strip() in ("—", "-"):
                m = DKT_RE.search(entry) or DKT_RE.search(g("significance"))
                dkt = m.group(1) if m else ""
            out.append({
                "date": g("date"),
                "entry": entry,
                "filedBy": fb,
                "filedByGroup": party_group(fb),
                "significance": sig,
                "categories": cats,
                "dkt": dkt.strip().strip("`"),
                "forum": (re.sub(r"[*_`]", "", forum).split(":")[0].strip() if multi else ""),
                "hot": hot,
            })
    return out, tagged

def case_meta(case_dir):
    """Best-effort: short name from folder, caption/case no./court from 00-master-summary.md."""
    meta = {"shortName": os.path.basename(os.path.normpath(case_dir)) if case_dir else ""}
    if not case_dir:
        return meta
    p = os.path.join(case_dir, "00-master-summary.md")
    if not os.path.exists(p):
        return meta
    t = open(p, encoding="utf-8").read()
    def grab(label):
        m = re.search(r"^\s*[-*]?\s*\*\*%s\.?:?\*\*:?\s*(.+)$" % re.escape(label), t, re.M | re.I)
        return m.group(1).strip() if m else ""
    meta["caseNo"] = clean_header_value(grab("Case No") or grab("Case Number") or grab("Docket No"))
    meta["court"] = clean_header_value(grab("Court"))
    meta["caption"] = clean_header_value(grab("Caption") or grab("Case Name"))
    return meta

# ---------- main ----------

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--case-dir", help="case folder containing 02/07 (and 00 for metadata)")
    ap.add_argument("--chron", help="path to 02-chronology.md (overrides --case-dir)")
    ap.add_argument("--docket", help="path to 07-procedural-history.md (overrides --case-dir)")
    ap.add_argument("--template", default=os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "view-template.html"))
    ap.add_argument("--out", required=True)
    ap.add_argument("--title"); ap.add_argument("--subtitle", default="")
    ap.add_argument("--dataset", choices=["chron", "docket", "both"], default="both", help="which files to load (default both; the page gets a tab for each)")
    ap.add_argument("--start", choices=["chron", "docket"], help="tab shown on open (default: docket if a docket filter is given, else chron)")
    ap.add_argument("--categories", default=""); ap.add_argument("--issues", default="")
    ap.add_argument("--witnesses", default=""); ap.add_argument("--filed-by", default="")
    ap.add_argument("--from", dest="date_from", default=""); ap.add_argument("--to", dest="date_to", default="")
    ap.add_argument("--hot", action="store_true"); ap.add_argument("--q", default="")
    ap.add_argument("--sort", choices=["asc", "desc"])
    ap.add_argument("--link-base", default=None, help="path from the saved page to the case folder (e.g. '../' under work-product/); omit for a page published to claude.ai, whose links show as text")
    ap.add_argument("--vault", default="", help="Obsidian vault name (vault.name in firm settings), for links to notes")
    a = ap.parse_args()

    chron_path = a.chron or (os.path.join(a.case_dir, "02-chronology.md") if a.case_dir else None)
    docket_path = a.docket or (os.path.join(a.case_dir, "07-procedural-history.md") if a.case_dir else None)

    chron, chron_tagged, legend = [], False, {"issues": {}, "witnesses": {}}
    docket, docket_tagged = [], False
    files, proc_text = [], ""
    if a.dataset in ("chron", "both") and chron_path and os.path.exists(chron_path):
        t = open(chron_path, encoding="utf-8").read()
        chron, chron_tagged = parse_chron(t); legend = parse_legend(t); files.append(os.path.basename(chron_path))
    if a.dataset in ("docket", "both") and docket_path and os.path.exists(docket_path):
        t = open(docket_path, encoding="utf-8").read()
        docket, docket_tagged = parse_docket(t); files.append(os.path.basename(docket_path)); proc_text = t
    if not chron and not docket:
        err = {"error": "no rows parsed", "chron": chron_path, "docket": docket_path}
        w = docket_warning(proc_text, docket) if proc_text else None
        if w: err["warning"] = w
        print(json.dumps(err)); sys.exit(1)

    # Fill legend labels for slugs used but not declared, so chips still render.
    for r in chron:
        for s in r["issues"]: legend["issues"].setdefault(s, {"label": s, "desc": ""})
        for s in r["witnesses"]: legend["witnesses"].setdefault(s, {"label": s, "desc": ""})

    lst = lambda s: [x.strip().lower() for x in s.split(",") if x.strip()]
    start = a.start or (a.dataset if a.dataset != "both" else ("docket" if (a.categories or a.filed_by) else "chron"))
    preset = {"dataset": start,
              "categories": lst(a.categories), "issues": lst(a.issues), "witnesses": lst(a.witnesses),
              "filedBy": [x.strip() for x in a.filed_by.split(",") if x.strip()],
              "from": a.date_from, "to": a.date_to, "hot": a.hot, "q": a.q, "sort": a.sort}

    # Validate requested slugs against what the files actually contain.
    problems = {}
    bad = [c for c in preset["categories"] if c not in CATS]
    if bad: problems["unknown_categories"] = bad
    present_cats = {c for r in docket for c in r["categories"]}
    missing = [c for c in preset["categories"] if c in CATS and c not in present_cats]
    if missing: problems["categories_with_no_rows"] = missing
    for k in ("issues", "witnesses"):
        used = {s for r in chron for s in r[k]}
        miss = [s for s in preset[k] if s not in used]
        if miss: problems[f"{k}_not_in_file"] = miss

    view = {
        "link": ({"base": a.link_base, "vault": a.vault} if a.link_base is not None else None),
        "case": case_meta(a.case_dir),
        "title": a.title or ("Docket Summary" if start == "docket" else "Chronology"),
        "subtitle": a.subtitle,
        "generated": datetime.date.today().isoformat(),
        "sourceFiles": files,
        "preset": preset,
        "legend": legend,
        "chron": chron,
        "docket": docket,
        "warnings": ([] if chron_tagged or not chron else ["02-chronology.md has no Issues/Witnesses columns — untagged"]) +
                    ([] if docket_tagged or not docket else ["07-procedural-history.md has no Category column — untagged"]) +
                    ([w] if (w := (docket_warning(proc_text, docket) if proc_text else None)) else []),
    }
    tpl = open(a.template, encoding="utf-8").read()
    page_title = view["title"] if a.title else (f"{view['case']['shortName']} {view['title']}".strip())
    html = tpl.replace("{{PAGE_TITLE}}", page_title).replace("{{VIEW_JSON}}", json.dumps(view, ensure_ascii=False).replace("</", "<\\/"))
    if "{{" in html:
        print(json.dumps({"error": "unreplaced template token"})); sys.exit(1)
    open(a.out, "w", encoding="utf-8").write(html)

    report = {"out": a.out, "chron_rows": len(chron), "docket_rows": len(docket),
              "chron_tagged": chron_tagged, "docket_tagged": docket_tagged,
              "warnings": view["warnings"], "problems": problems}
    print(json.dumps(report, ensure_ascii=False, indent=1))
    sys.exit(2 if problems else 0)

if __name__ == "__main__":
    main()
