#!/usr/bin/env python3
"""BartleBot team mode: profiles, roster, roles, queue names, intake markers.

Standard library only. Every command takes the BartleBot folder as its first
argument. Runtime copy: <BartleBot folder>/_system/scripts/team.py.

  mode         ROOT                              -> solo | team
  whoami       ROOT --email E                    -> the user's profile (JSON); exit 2 if none
  role         ROOT --email E --case CASE        -> role and write permission (JSON)
                                                    (--case _firm for firm-wide files)
  followed     ROOT --email E                    -> cases the user follows, one per line
  managed      ROOT --email E                    -> cases the user is acting manager of now (JSON)
  roster       ROOT [--write]                    -> case roster (markdown) and problems
  queue-name   ROOT --case CASE --initials I --type T --slug S
                                                 -> new queue file path + suggested_at
  queue-list   ROOT --case CASE                  -> pending queue items, oldest first (JSON)
  queue-move   ROOT --case CASE --file NAME --to applied|flagged|ignored [--note TEXT]
                                                    (finds NAME in the queue or in _flagged/)
  stale        ROOT --case CASE [--hours 48]     -> queue items older than N hours
  intake-mark  ROOT (--file PATH | --sha SHA --name NAME) --initials I [--case CASE] [--dest DEST]
                                                 -> CLAIMED, or SEEN (exit 3) with the marker
  intake-done  ROOT --sha SHA --dest DEST        -> record where the document was filed
  sha256       PATH
  problems     ROOT [--json]                     -> sync conflicts, FAILED runs, roster issues; skips
                                                    fingerprints in manager-runs/ignored-problems.md
  ignore-problem ROOT --fingerprint F --initials I -> log a problem as ignored for good
  deciders     ROOT --case CASE                  -> who decides the case's items today, with the
                                                    SHA-256 of their email (JSON); solo: empty list
  fingerprint  NAME                              -> NAME as a stable id safe for a database path
  dashboard-follows ROOT                         -> {"<sha256 of email>": {"cases": [...]}} for the
                                                    shared dashboard's follows/ documents (JSON)

Exit codes: 0 ok, 2 no profile for that email, 3 already seen, 4 bad input.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import sys

FIRM = "_firm"
ROLES = ("manager", "backup", "subscriber")
EXCLUDED_DIRS = {"zz_closed"}


# ---------- small parsers ----------

def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def frontmatter(text):
    """Flat YAML front matter, plus one level of nesting (key: then indented keys)."""
    m = re.match(r"^---\s*\n(.*?)\n---\s*(\n|$)", text, re.S)
    if not m:
        return {}, text
    data, parent = {}, None
    for raw in m.group(1).splitlines():
        line = raw.split(" #", 1)[0].rstrip() if not raw.lstrip().startswith("#") else ""
        if not line.strip():
            continue
        indent = len(line) - len(line.lstrip())
        key, _, val = line.strip().partition(":")
        key, val = key.strip(), val.strip()
        if indent and parent is not None:
            data.setdefault(parent, {})
            if isinstance(data[parent], dict):
                data[parent][key] = parse_val(val)
            continue
        if val == "":
            parent = key
            data[key] = {}
        else:
            parent = None
            data[key] = parse_val(val)
    return data, text[m.end():]


def parse_val(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    if v.startswith("[") and v.endswith("]"):
        return [x.strip().strip("\"'") for x in v[1:-1].split(",") if x.strip()]
    return v


def tables(body):
    """Return {header tuple (lowercased): [row dicts]} for every markdown table."""
    out, lines, i = {}, body.splitlines(), 0
    while i < len(lines):
        if lines[i].strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in lines[i].strip().strip("|").split("|")]
            rows, j = [], i + 2
            while j < len(lines) and lines[j].strip().startswith("|"):
                cells = [c.strip() for c in lines[j].strip().strip("|").split("|")]
                rows.append({head[k].lower(): (cells[k] if k < len(cells) else "") for k in range(len(head))})
                j += 1
            out[tuple(h.lower() for h in head)] = rows
            i = j
        else:
            i += 1
    return out


def parse_date(s):
    s = (s or "").strip()
    if not s or s.startswith("{"):
        return None
    try:
        return dt.date.fromisoformat(s[:10])
    except ValueError:
        return None


def today():
    return dt.date.today()


# ---------- firm, profiles, cases ----------

def firm_settings(root):
    p = os.path.join(root, "_system", "firm-settings.md")
    if not os.path.exists(p):
        return {}
    return frontmatter(read(p))[0]


def mode(root):
    team = firm_settings(root).get("team")
    m = team.get("mode", "solo") if isinstance(team, dict) else "solo"
    return "team" if str(m).strip().lower() == "team" else "solo"


def users_dir(root):
    return os.path.join(root, "_system", "users")


def profiles(root):
    d, out = users_dir(root), []
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith(".md") or name.endswith("-email-log.md") or is_conflict_name(name, d):
            continue
        fm, body = frontmatter(read(os.path.join(d, name)))
        if not fm.get("initials"):
            continue
        t = tables(body)
        cases, coverage = {}, []
        for head, rows in t.items():
            if head[:2] == ("case", "role"):
                for r in rows:
                    c, role = r.get("case", ""), r.get("role", "").lower()
                    if c and not c.startswith("{") and role in ROLES:
                        cases[c] = role
            elif head[:2] == ("case", "covering for"):
                for r in rows:
                    if r.get("case") and not r["case"].startswith("{"):
                        coverage.append({"case": r["case"], "for": r.get("covering for", ""),
                                         "until": r.get("until", ""), "agreed": r.get("agreed", "")})
        fm["file"] = os.path.join("_system", "users", name)
        fm["cases"] = cases
        fm["coverage"] = coverage
        out.append(fm)
    return out


def find_user(root, email):
    e = (email or "").strip().lower()
    hits = [p for p in profiles(root) if str(p.get("email", "")).strip().lower() == e]
    return hits[0] if hits else None


def away(p):
    d = parse_date(str(p.get("away_until", "")))
    return bool(d and d >= today())


def case_folders(root):
    out = []
    for name in sorted(os.listdir(root)):
        full = os.path.join(root, name)
        if name.startswith(("_", ".")) or name in EXCLUDED_DIRS or not os.path.isdir(full):
            continue
        if os.path.exists(os.path.join(full, "00-master-summary.md")):
            out.append(name)
    return out


def case_people(root, case, profs=None):
    profs = profs if profs is not None else profiles(root)
    res = {"manager": [], "backup": [], "subscriber": []}
    for p in profs:
        r = p["cases"].get(case)
        if r:
            res[r].append(p)
    return res


def firm_people(profs):
    return ([p for p in profs if str(p.get("firm_role", "")).lower() == "firm-manager"],
            [p for p in profs if str(p.get("firm_role", "")).lower() == "firm-backup"])


def acting_for(root, case, profs=None):
    """Return (acting profile or None, reason)."""
    profs = profs if profs is not None else profiles(root)
    if case == FIRM:
        mgrs, bks = firm_people(profs)
    else:
        ppl = case_people(root, case, profs)
        mgrs, bks = ppl["manager"], ppl["backup"]
    label = "firm-wide manager" if case == FIRM else "manager"
    if len(mgrs) > 1:
        return None, "double claim: %s all claim %s; nothing is applied until they settle it" % (
            ", ".join(p["initials"] for p in mgrs), label)
    if len(bks) > 1:
        return None, "two backups claimed (%s); settle before relying on coverage" % ", ".join(p["initials"] for p in bks)
    # agreed coverage entry in the backup's own profile
    for b in bks:
        for c in b["coverage"]:
            u = parse_date(c["until"])
            if c["case"] == case and u and u >= today():
                return b, "%s is covering by agreement until %s" % (b["initials"], u)
    if not mgrs:
        return None, "unmanaged: no %s" % label
    m = mgrs[0]
    if away(m):
        if bks and not away(bks[0]):
            return bks[0], "%s away until %s; backup %s acts" % (m["initials"], m.get("away_until"), bks[0]["initials"])
        return None, "%s away until %s and no available backup" % (m["initials"], m.get("away_until"))
    return m, "%s is %s" % (m["initials"], label)


# ---------- commands ----------

def cmd_mode(a):
    print(mode(a.root))


def cmd_whoami(a):
    p = find_user(a.root, a.email)
    if not p:
        print(json.dumps({"error": "no profile in _system/users/ carries %s; run setup (join mode)" % a.email}))
        sys.exit(2)
    print(json.dumps(p, indent=2, default=str))


def cmd_role(a):
    m = mode(a.root)
    if m == "solo":
        print(json.dumps({"mode": "solo", "case": a.case, "can_write": True,
                          "reason": "solo mode: no roles or queues"}))
        return
    me = find_user(a.root, a.email)
    if not me:
        print(json.dumps({"mode": "team", "error": "no profile carries %s; run setup in join mode before writing anything" % a.email,
                          "can_write": False}))
        sys.exit(2)
    if a.case != FIRM and a.case not in case_folders(a.root):
        print(json.dumps({"mode": "team", "case": a.case, "can_write": False,
                          "error": "no case folder named %s with 00-master-summary.md" % a.case}))
        sys.exit(4)
    acting, why = acting_for(a.root, a.case)
    if a.case == FIRM:
        my_role = str(me.get("firm_role", "none"))
    else:
        my_role = me["cases"].get(a.case, "not-followed")
    can = bool(acting and acting["initials"] == me["initials"])
    queue = os.path.join("_system", "_queue") if a.case == FIRM else os.path.join(a.case, "_queue")
    print(json.dumps({"mode": "team", "case": a.case, "user": me["initials"], "role": my_role,
                      "acting_manager": acting["initials"] if acting else None, "reason": why,
                      "can_write": can, "queue": None if can else queue}, indent=2))


def cmd_followed(a):
    if mode(a.root) == "solo":
        for c in case_folders(a.root):
            print(c)
        return
    me = find_user(a.root, a.email)
    if not me:
        sys.exit(2)
    for c in sorted(me["cases"]):
        print(c)


def cmd_managed(a):
    me = find_user(a.root, a.email)
    if not me:
        sys.exit(2)
    profs, out = profiles(a.root), []
    for c in case_folders(a.root):
        acting, why = acting_for(a.root, c, profs)
        mine = me["cases"].get(c)
        if (acting and acting["initials"] == me["initials"]) or mine in ("manager", "backup"):
            out.append({"case": c, "my_role": mine, "acting": bool(acting and acting["initials"] == me["initials"]),
                        "reason": why})
    acting, why = acting_for(a.root, FIRM, profs)
    print(json.dumps({"user": me["initials"],
                      "firm_queue": bool(acting and acting["initials"] == me["initials"]),
                      "firm_reason": why, "cases": out}, indent=2))


def fingerprint(text):
    """A stable id that is also a legal database path segment: letters, digits, _ - . only."""
    f = re.sub(r"[^A-Za-z0-9_.-]+", "-", str(text)).strip("-.")
    return f[:150] or "item"


class Issue(str):
    """A problem line that also carries a stable fingerprint (type plus what it concerns)."""

    def __new__(cls, kind, subject, text):
        o = super().__new__(cls, text)
        o.fingerprint = fingerprint("problem-%s--%s" % (kind, subject))
        return o


def ignored_problems_path(root):
    return os.path.join(root, "_system", "manager-runs", "ignored-problems.md")


def ignored_problems(root):
    """Fingerprints a manager chose to ignore for good (first cell of each table row)."""
    p, out = ignored_problems_path(root), set()
    if os.path.exists(p):
        for line in read(p).splitlines():
            if line.strip().startswith("|"):
                cell = line.strip().strip("|").split("|")[0].strip().strip("`")
                if cell and cell.lower() != "fingerprint" and not re.fullmatch(r"[\s:-]+", cell):
                    out.add(cell)
    return out


def roster_data(root):
    profs = profiles(root)
    cases = case_folders(root)
    rows, issues = [], []
    for c in cases:
        ppl = case_people(root, c, profs)
        mgr = ppl["manager"]
        away_until = ", ".join(str(p.get("away_until")) for p in mgr if away(p))
        rows.append((c, ", ".join(p["initials"] for p in mgr) or "**unmanaged**",
                     ", ".join(p["initials"] for p in ppl["backup"]),
                     ", ".join(p["initials"] for p in ppl["subscriber"]), away_until))
        if len(mgr) > 1:
            issues.append(Issue("double-claim", c, "Double claim on %s: %s each list it as manager." % (c, ", ".join(p["initials"] for p in mgr))))
        if not mgr:
            issues.append(Issue("unmanaged-case", c, "Unmanaged case: %s." % c))
        if len(ppl["backup"]) > 1:
            issues.append(Issue("two-backups", c, "Two backups on %s: %s." % (c, ", ".join(p["initials"] for p in ppl["backup"]))))
    known = set(cases)
    for p in profs:
        for c in p["cases"]:
            if c not in known:
                issues.append(Issue("inactive-case-in-profile", "%s-%s" % (p["initials"], c),
                                    "%s's profile lists %s, which is not an active case folder." % (p["initials"], c)))
    fm, fb = firm_people(profs)
    if len(fm) != 1:
        issues.append(Issue("firm-manager", FIRM, "Firm-wide manager: %s." % ("none named" if not fm else "claimed by " + ", ".join(p["initials"] for p in fm))))
    for p in profs:
        if not str(p.get("inbox_folder", "")).strip():
            issues.append(Issue("no-private-inbox", p["initials"], "%s has no private inbox set (inbox_folder); setup, Step 13." % p["initials"]))
    emails = {}
    for p in profs:
        emails.setdefault(str(p.get("email", "")).lower(), []).append(p["initials"])
    for e, who in emails.items():
        if len(who) > 1:
            issues.append(Issue("shared-email", "-".join(who), "Profiles %s share the email %s." % (", ".join(who), e)))
    return profs, rows, issues, fm, fb


def cmd_roster(a):
    profs, rows, issues, fm, fb = roster_data(a.root)
    lines = ["# Case Roster", "",
             "*Generated %s by team.py from `_system/users/`. Do not edit; rebuild it with `team.py roster --write`.*" % dt.datetime.now().strftime("%Y-%m-%d %H:%M"),
             "",
             "Firm-wide manager: %s. Firm-wide backup: %s." % (", ".join(p["initials"] for p in fm) or "none",
                                                              ", ".join(p["initials"] for p in fb) or "none"),
             "",
             "| Case | Manager | Backup | Subscribers | Manager away until |",
             "|------|---------|--------|-------------|--------------------|"]
    lines += ["| %s | %s | %s | %s | %s |" % r for r in rows]
    lines += ["", "## Users", "", "| Initials | Name | Firm role | Away until | Run cadence |",
              "|---|---|---|---|---|"]
    for p in profs:
        lines.append("| %s | %s | %s | %s | %s |" % (p["initials"], p.get("name", ""), p.get("firm_role", ""),
                                                   p.get("away_until", "") or "", p.get("run_cadence", "")))
    lines += ["", "## Problems", ""] + (["- " + i for i in issues] or ["- None."])
    text = "\n".join(lines) + "\n"
    if a.write:
        with open(os.path.join(a.root, "_system", "case-roster.md"), "w", encoding="utf-8") as f:
            f.write(text)
    print(text)


def queue_dir(root, case):
    return os.path.join(root, "_system", "_queue") if case == FIRM else os.path.join(root, case, "_queue")


def ensure_queue(root, case):
    q = queue_dir(root, case)
    for sub in ("", "_applied", "_flagged", "_ignored"):
        os.makedirs(os.path.join(q, sub), exist_ok=True)
    return q


def slugify(s):
    s = re.sub(r"[^A-Za-z0-9]+", "-", s).strip("-").lower()
    return s[:50] or "item"


def cmd_queue_name(a):
    if a.case != FIRM and not os.path.isdir(os.path.join(a.root, a.case)):
        print("no case folder %s" % a.case)
        sys.exit(4)
    q = ensure_queue(a.root, a.case)
    now = dt.datetime.now()
    base = "%s_%s_%s_%s" % (now.strftime("%Y-%m-%d_%H%M"), a.initials.upper(), slugify(a.type), slugify(a.slug))
    name, n = base + ".md", 2
    while os.path.exists(os.path.join(q, name)):
        name, n = "%s-%d.md" % (base, n), n + 1
    tz = now.astimezone().strftime("%Z")
    print(json.dumps({"path": os.path.join(q, name), "suggested_at": now.strftime("%Y-%m-%d %H:%M ") + tz}))


def item_time(name, path):
    m = re.match(r"(\d{4}-\d{2}-\d{2})_(\d{4})_", name)
    if m:
        try:
            return dt.datetime.strptime(m.group(1) + m.group(2), "%Y-%m-%d%H%M")
        except ValueError:
            pass
    return dt.datetime.fromtimestamp(os.path.getmtime(path))


def pending(root, case):
    q = queue_dir(root, case)
    if not os.path.isdir(q):
        return []
    out = []
    for name in os.listdir(q):
        p = os.path.join(q, name)
        if os.path.isfile(p) and not name.startswith("."):
            fm = frontmatter(read(p))[0] if name.endswith(".md") else {}
            out.append({"file": name, "fingerprint": fingerprint(name), "time": item_time(name, p), "type": fm.get("type", ""),
                        "suggested_by": fm.get("suggested_by", ""), "target_file": fm.get("target_file", ""),
                        "conflict": is_conflict_name(name, q)})
    return sorted(out, key=lambda x: (x["time"], x["file"]))


def cmd_queue_list(a):
    print(json.dumps(pending(a.root, a.case), indent=2, default=str))


def cmd_queue_move(a):
    q = queue_dir(a.root, a.case)
    src = os.path.join(q, a.file)
    if not os.path.isfile(src) and a.to != "flagged":
        src = os.path.join(q, "_flagged", a.file)   # deciding an item flagged by an earlier run
    if not os.path.isfile(src):
        print("not found: %s (looked in the queue and in _flagged/)" % os.path.join(q, a.file))
        sys.exit(4)
    dest_dir = os.path.join(q, "_" + a.to)
    os.makedirs(dest_dir, exist_ok=True)
    dest = os.path.join(dest_dir, a.file)
    if os.path.exists(dest):
        print("already exists: %s" % dest)
        sys.exit(4)
    os.rename(src, dest)
    if a.note:
        with open(dest, "a", encoding="utf-8") as f:
            f.write("\n\n## Manager decision\n%s — %s\n" % (dt.datetime.now().strftime("%Y-%m-%d %H:%M"), a.note))
    print(dest)


def cmd_stale(a):
    cutoff = dt.datetime.now() - dt.timedelta(hours=a.hours)
    for it in pending(a.root, a.case):
        if it["time"] < cutoff:
            print("%s\t%s\t%s" % (it["time"].strftime("%Y-%m-%d %H:%M"), it["suggested_by"], it["file"]))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def cmd_sha(a):
    print(sha256(a.path))


def seen_dir(root):
    d = os.path.join(root, "_system", "intake-seen")
    os.makedirs(d, exist_ok=True)
    return d


def cmd_intake_mark(a):
    if not a.file and not a.sha:
        print("give --file or --sha")
        sys.exit(4)
    digest = (a.sha or sha256(a.file)).lower()
    if not re.fullmatch(r"[0-9a-f]{64}", digest):
        print("bad sha256: " + digest)
        sys.exit(4)
    path = os.path.join(seen_dir(a.root), digest + ".md")
    body = ("initials: %s\ndate: %s\ncase: %s\nfile: %s\nfiled_to: %s\n" % (
        a.initials.upper(), dt.datetime.now().strftime("%Y-%m-%d %H:%M"), a.case or "{unknown}",
        a.name or os.path.basename(a.file or ""), a.dest or "{pending}"))
    try:
        fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o644)
    except FileExistsError:
        print("SEEN " + digest)
        print(read(path))
        sys.exit(3)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        f.write(body)
    print("CLAIMED " + digest)


def cmd_intake_done(a):
    path = os.path.join(seen_dir(a.root), a.sha + ".md")
    if not os.path.exists(path):
        print("no marker " + a.sha)
        sys.exit(4)
    text = re.sub(r"^filed_to: .*$", "filed_to: " + a.dest.replace("\\", "/"), read(path), flags=re.M)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(path)


def is_conflict_name(name, folder):
    """Dropbox 'conflicted copy', or OneDrive's '<name>-<COMPUTER>.<ext>' beside '<name>.<ext>'."""
    if "conflicted copy" in name.lower():
        return True
    stem, ext = os.path.splitext(name)
    m = re.match(r"^(.*)-([A-Z0-9][A-Z0-9-]{1,30})$", stem)
    return bool(m and os.path.exists(os.path.join(folder, m.group(1) + ext)))


def all_problems(root):
    out = []
    _, _, issues, _, _ = roster_data(root)
    out += issues
    watch = [users_dir(root), os.path.join(root, "_system", "intake-seen"), queue_dir(root, FIRM)]
    watch += [queue_dir(root, c) for c in case_folders(root)]
    for d in watch:
        if os.path.isdir(d):
            for n in sorted(os.listdir(d)):
                if is_conflict_name(n, d):
                    rel = os.path.relpath(os.path.join(d, n), root).replace(os.sep, "/")
                    out.append(Issue("sync-conflict", rel, "Sync conflict: %s" % rel))
    runs = os.path.join(root, "_system", "manager-runs")
    if os.path.isdir(runs):
        for n in sorted(os.listdir(runs)):
            if n.endswith("_FAILED.md"):
                out.append(Issue("failed-run", n, "Failed scheduled run: _system/manager-runs/%s" % n))
    skip = ignored_problems(root)
    return [o for o in out if o.fingerprint not in skip]


def cmd_problems(a):
    out = all_problems(a.root)
    if a.json:
        print(json.dumps([{"fingerprint": o.fingerprint, "problem": str(o)} for o in out], indent=2))
        return
    print("\n".join("- " + o for o in out) if out else "- None.")


def cmd_ignore_problem(a):
    """Record a problem (an item with no queue file) as ignored for good."""
    fp = fingerprint(a.fingerprint)
    p = ignored_problems_path(a.root)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    if fp in ignored_problems(a.root):
        print("already ignored: " + fp)
        return
    new = not os.path.exists(p)
    with open(p, "a", encoding="utf-8") as f:
        if new:
            f.write("# Ignored Problems\n\n*Problems a manager chose to ignore for good on the Decisions page. "
                    "`team.py problems` skips them. Delete a row to have the problem raised again.*\n\n"
                    "| Fingerprint | Ignored by | Date |\n|---|---|---|\n")
        f.write("| %s | %s | %s |\n" % (fp, a.initials.upper(), today().isoformat()))
    print(p)


def email_hash(p):
    e = str(p.get("email", "")).strip().lower()
    return hashlib.sha256(e.encode("utf-8")).hexdigest() if e and not e.startswith("{") else ""


def cmd_deciders(a):
    """Who may decide a case's items today (the acting manager; _firm: the firm-wide manager)."""
    if mode(a.root) == "solo":
        print(json.dumps({"mode": "solo", "case": a.case, "deciders": [], "reason": "solo mode: the user decides everything"}))
        return
    acting, why = acting_for(a.root, a.case)
    ds = [{"initials": acting["initials"], "email_sha256": email_hash(acting)}] if acting and email_hash(acting) else []
    print(json.dumps({"mode": "team", "case": a.case, "deciders": ds, "reason": why}, indent=2))


def cmd_fingerprint(a):
    print(fingerprint(a.name))


def cmd_dashboard_follows(a):
    """Followed cases per user, keyed by the SHA-256 of the lowercased email (no emails stored)."""
    out = {}
    for p in profiles(a.root):
        h = email_hash(p)
        if h:
            out[h] = {"cases": sorted(p["cases"])}
    print(json.dumps(out, indent=2))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)

    def add(name, fn, *opts):
        p = sp.add_parser(name)
        p.add_argument("root")
        for o in opts:
            o(p)
        p.set_defaults(fn=fn)
        return p

    email = lambda p: p.add_argument("--email", required=True)
    case = lambda p: p.add_argument("--case", required=True)
    add("mode", cmd_mode)
    add("whoami", cmd_whoami, email)
    add("role", cmd_role, email, case)
    add("followed", cmd_followed, email)
    add("managed", cmd_managed, email)
    add("roster", cmd_roster, lambda p: p.add_argument("--write", action="store_true"))
    add("queue-name", cmd_queue_name, case, lambda p: p.add_argument("--initials", required=True),
        lambda p: p.add_argument("--type", required=True), lambda p: p.add_argument("--slug", required=True))
    add("queue-list", cmd_queue_list, case)
    add("queue-move", cmd_queue_move, case, lambda p: p.add_argument("--file", required=True),
        lambda p: p.add_argument("--to", required=True, choices=("applied", "flagged", "ignored")),
        lambda p: p.add_argument("--note", default=""))
    add("stale", cmd_stale, case, lambda p: p.add_argument("--hours", type=float, default=48))
    add("intake-mark", cmd_intake_mark, lambda p: p.add_argument("--file", default=""),
        lambda p: p.add_argument("--sha", default=""), lambda p: p.add_argument("--name", default=""),
        lambda p: p.add_argument("--initials", required=True), lambda p: p.add_argument("--case", default=""),
        lambda p: p.add_argument("--dest", default=""))
    add("intake-done", cmd_intake_done, lambda p: p.add_argument("--sha", required=True),
        lambda p: p.add_argument("--dest", required=True))
    add("problems", cmd_problems, lambda p: p.add_argument("--json", action="store_true"))
    add("ignore-problem", cmd_ignore_problem, lambda p: p.add_argument("--fingerprint", required=True),
        lambda p: p.add_argument("--initials", required=True))
    add("deciders", cmd_deciders, case)
    add("dashboard-follows", cmd_dashboard_follows)
    s = sp.add_parser("sha256")
    s.add_argument("path")
    s.set_defaults(fn=cmd_sha)
    s = sp.add_parser("fingerprint")
    s.add_argument("name")
    s.set_defaults(fn=cmd_fingerprint)
    a = ap.parse_args()
    if hasattr(a, "root") and not os.path.isdir(a.root):
        print("not a folder: %s" % a.root)
        sys.exit(4)
    a.fn(a)


if __name__ == "__main__":
    main()
