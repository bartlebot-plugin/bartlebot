#!/usr/bin/env python3
"""Add a **File:** link to the opinion PDF at the top of each case summary.

For every `*Case_Summary*.md` under a case's `legal-research/` folder that has
no **File:** line near the top, find the Westlaw PDF of the opinion and insert,
right after the summary's title line:

    **File:** [Amaro v Anaheim Arena Management LLC.pdf](../settlement-approval/Amaro%20v%20Anaheim%20Arena%20Management%20LLC.pdf)

(plus the highlighted copy, when one exists). The link is relative to the
summary (protocols §20). Matching never guesses:

  1. the italic case name in the summary's title, normalized (case, punctuation,
     and "v."/"v" differences ignored), must equal a PDF's name with any court
     parenthetical removed; when several PDFs share that name, the
     parenthetical must appear in the title's citation (e.g. "9th Cir", "956");
  2. failing that, the summary's file name (before "_Case_Summary") must equal
     the start of exactly one PDF name;
  3. identical copies filed in several issue folders count as one (the
     nearest is linked); different files with the same name are ambiguous.

PDFs are searched in the summary's own case first, then in every case's
legal-research/ (a cross-case link). Anything unmatched or ambiguous is
reported, not linked. Closed cases in zz_closed/ are skipped unless named
with --case (their PDFs can still be linked from an active case).

Usage:
  python3 -I -B link_summary_pdfs.py "<BartleBot folder>"             # dry run
  python3 -I -B link_summary_pdfs.py "<root>" --apply [--case Smith-v-Acme]
With --apply, each changed summary is first copied to
_system/link-reports/backups/<timestamp>/<case>/<path>; the report goes to
_system/link-reports/YYYY-MM-DD_summary-pdf-links[_dry-run].md.
"""
import argparse
import datetime
import hashlib
import os
import re
import shutil
import sys
from urllib.parse import quote

sys.dont_write_bytecode = True

STOP = {'in', 're', 'the', 'of', 'people', 'us', 'united', 'states', 'ex', 'rel', 'v', 'matter', 'state'}
CHECK_TOK = re.compile(r'^(\d{4}|\d+(st|nd|rd|th)|cir)$')
FILE_LINE_RE = re.compile(r'^\s*\*\*File:?\*\*', re.M)
TITLE_RE = re.compile(r'^#\s+(.*)$', re.M)
ITALIC_RE = re.compile(r'\*([^*]+)\*')
PAREN_RE = re.compile(r'\s*\(([^()]*)\)\s*')


def norm(s):
    s = s.lower().replace('&', ' and ')
    s = re.sub(r'\bv\.?(?=\s)', 'v', s)
    s = re.sub(r"[.,'’`\"]", '', s)
    s = re.sub(r'[^a-z0-9]+', ' ', s)
    return ' '.join(s.split())


def enc(path):
    return quote(path, safe="/-_.~()!$&'*+,;=:@")


def cases(root, only):
    out = []
    # Closed cases (zz_closed/) are processed only when named with --case;
    # their PDFs stay in the cross-case search index either way.
    closed = os.path.join(root, 'zz_closed')
    for parent in (root, closed):
        if not os.path.isdir(parent):
            continue
        for name in sorted(os.listdir(parent)):
            p = os.path.join(parent, name)
            if name.startswith(('_', '.')) or not os.path.isfile(os.path.join(p, '00-master-summary.md')):
                continue
            if only:
                selected = name in only
            else:
                selected = parent != closed
            out.append((name, p, selected))
    return out


def pdf_index(case_dir):
    """[(abs_path, base_norm, paren_text, is_highlighted)] for opinion PDFs."""
    lr = os.path.join(case_dir, 'legal-research')
    out = []
    if not os.path.isdir(lr):
        return out
    for d, dirs, files in os.walk(lr):
        dirs[:] = [x for x in dirs if not x.startswith(('.', '_')) or 'westlaw' in x.lower()]
        for f in files:
            if not f.lower().endswith('.pdf'):
                continue
            stem = re.sub(r'^\d{1,3}\s*-\s*', '', f[:-4])   # Westlaw download number
            stem = re.sub(r'\s*\(\d{1,2}\)$', '', stem)            # "(1)" re-download marker
            hl = bool(re.search(r'[_ -]highlighted$', stem, re.I))
            if hl:
                stem = re.sub(r'[_ -]highlighted$', '', stem, flags=re.I)
            parens = ' '.join(PAREN_RE.findall(stem))
            base = PAREN_RE.sub(' ', stem)
            out.append((os.path.join(d, f), norm(base), norm(parens), hl))
    return out


_sig_cache = {}


def sig(p):
    if p not in _sig_cache:
        h = hashlib.md5()
        with open(p, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
        _sig_cache[p] = h.hexdigest()
    return _sig_cache[p]


def _same_name(c):
    stem = re.sub(r'^\d{1,3}\s*-\s*', '', os.path.basename(c)[:-4])
    return re.sub(r'\s*\(\d+\)$', '', stem).lower()   # "Name (1).pdf" re-downloads


def collapse(cands, note_dir):
    """Identical copies, or copies with the same file name (separate Westlaw
    downloads of one opinion filed in different issue folders) -> the nearest
    one. Different names -> None (ambiguous)."""
    if not cands:
        return None, 'no matching PDF'
    if len({sig(c) for c in cands}) == 1 or len({_same_name(c) for c in cands}) == 1:
        return min(cands, key=lambda c: len(os.path.relpath(c, note_dir))), None
    return None, f'{len(cands)} differently named PDFs match: ' + '; '.join(
        sorted({os.path.basename(c) for c in cands}))


def find(summary_path, title, own_idx, all_idx):
    note_dir = os.path.dirname(summary_path)
    m = ITALIC_RE.search(title)
    case_name = norm(m.group(1)) if m else ''
    cite = norm(title)
    stem = re.sub(r'[_ ]?case[_ ]summary$', '', os.path.basename(summary_path)[:-3], flags=re.I)
    stem_n = norm(stem.replace('_', ' '))
    last_why = 'no matching PDF'
    for idx in (own_idx, all_idx):
        origs = [e for e in idx if not e[3]]
        # 1. exact case-name match
        hits = [e for e in origs if case_name and e[1] == case_name]
        # a court/year parenthetical in the PDF name must not contradict the title
        hits = [e for e in hits if not (set(t for t in e[2].split() if CHECK_TOK.match(t)) - set(cite.split()))]
        if len(hits) > 1:
            ctoks = set(cite.split())
            narrowed = [e for e in hits if e[2] and set(e[2].split()) <= ctoks]
            unpar = [e for e in hits if not e[2]]
            hits = narrowed or (unpar if len({sig(e[0]) for e in unpar}) == 1 else hits)
        # 2. summary file-name prefix
        if not hits and stem_n:
            hits = [e for e in origs if e[1] == stem_n or e[1].startswith(stem_n + ' ')]
            # sanity check: the title's lead party name must appear in the PDF name
            key = next((t for t in case_name.split() if t not in STOP), '')
            if key:
                hits = [e for e in hits if key in e[1].split()]
            hits = [e for e in hits if not (set(t for t in e[2].split() if CHECK_TOK.match(t)) - set(cite.split()))]
        if hits:
            target, why = collapse([e[0] for e in hits], note_dir)
            if target:
                tb = next(e for e in hits if e[0] == target)
                hl = [e[0] for e in idx if e[3] and ((e[1] == tb[1] and e[2] == tb[2]) or e[1] == stem_n)]
                hl_t = collapse(hl, note_dir)[0] if hl else None
                return target, hl_t, None
            last_why = why
            break
        # 3. only a highlighted copy named after the summary (e.g. Name_Highlighted.pdf)
        hl = [e[0] for e in idx if e[3] and stem_n and e[1] == stem_n]
        if hl:
            t, why = collapse(hl, note_dir)
            if t:
                return None, t, None
    return None, None, last_why


def main():
    ap = argparse.ArgumentParser(description='Link case summaries to their opinion PDFs.')
    ap.add_argument('root')
    ap.add_argument('--case', action='append',
                    help='Limit to this case folder (repeatable); closed cases in zz_closed/ are skipped unless named here')
    ap.add_argument('--apply', action='store_true')
    ap.add_argument('--no-backup', action='store_true')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if not os.path.isdir(os.path.join(root, '_system')):
        sys.exit(f'Error: {root} does not look like a BartleBot folder (no _system/).')
    allc = cases(root, set(a.case) if a.case else None)
    idx = {name: pdf_index(p) for name, p, _ in allc}
    everything = [e for v in idx.values() for e in v]
    now = datetime.datetime.now()
    stamp = now.strftime('%Y-%m-%d_%H%M')
    reports = os.path.join(root, '_system', 'link-reports')
    tot = linked = has_line = 0
    lines_out, problems = [], []
    for name, cdir, selected in allc:
        if not selected:
            continue
        lr = os.path.join(cdir, 'legal-research')
        for d, dirs, files in os.walk(lr):
            dirs[:] = [x for x in dirs if not x.startswith(('.', '_'))]
            for f in sorted(files):
                if not (f.lower().endswith('.md') and re.search(r'case[_ ]summary', f, re.I)):
                    continue
                p = os.path.join(d, f)
                rel = os.path.relpath(p, cdir).replace(os.sep, '/')
                tot += 1
                try:
                    s = open(p, encoding='utf-8', newline='').read()
                except (OSError, UnicodeDecodeError) as e:
                    problems.append((name, rel, f'unreadable: {e}'))
                    continue
                head = '\n'.join(s.splitlines()[:20])
                if FILE_LINE_RE.search(head):
                    has_line += 1
                    continue
                tm = TITLE_RE.search(s)
                if not tm:
                    problems.append((name, rel, 'no title line'))
                    continue
                target, hl, why = find(p, tm.group(1), idx[name], everything)
                if not target and not hl:
                    problems.append((name, rel, why))
                    continue
                nd = os.path.dirname(p)
                parts = []
                if target:
                    parts.append(f'[{os.path.basename(target)}]({enc(os.path.relpath(target, nd).replace(os.sep, "/"))})')
                if hl:
                    parts.append(f'highlighted: [{os.path.basename(hl)}]({enc(os.path.relpath(hl, nd).replace(os.sep, "/"))})')
                link = '; '.join(parts)
                nl = '\r\n' if '\r\n' in s else '\n'
                insert = f'{nl}{nl}**File:** {link}'
                new = s[:tm.end()] + insert + s[tm.end():]
                linked += 1
                lines_out.append((name, rel, os.path.relpath(target or hl, root).replace(os.sep, '/')))
                if a.apply:
                    if not a.no_backup:
                        bk = os.path.join(reports, 'backups', stamp, name, os.path.relpath(p, cdir))
                        os.makedirs(os.path.dirname(bk), exist_ok=True)
                        shutil.copy2(p, bk)
                    with open(p, 'w', encoding='utf-8', newline='') as fh:
                        fh.write(new)
    summary = (f'summaries: {tot}; already had a File line: {has_line}; '
               f'linked{"" if a.apply else " (dry run)"}: {linked}; unmatched or ambiguous: {len(problems)}')
    print(summary)
    rp = os.path.join(reports, f'{now:%Y-%m-%d}_summary-pdf-links{"" if a.apply else "_dry-run"}.md')
    os.makedirs(reports, exist_ok=True)
    with open(rp, 'w', encoding='utf-8') as fh:
        fh.write(f'# Case-summary PDF links — {now:%Y-%m-%d %H:%M}\n\n{summary}\n\n')
        if problems:
            fh.write('## Not linked\n\n| Case | Summary | Problem |\n|---|---|---|\n')
            for c, r, w in problems:
                fh.write(f'| {c} | {r} | {w} |\n')
            fh.write('\n')
        if lines_out:
            fh.write('## Linked\n\n| Case | Summary | PDF |\n|---|---|---|\n')
            for c, r, t in lines_out:
                fh.write(f'| {c} | {r} | {t} |\n')
    print(f'Report: {rp}')


if __name__ == '__main__':
    main()
