#!/usr/bin/env python3
"""Link case-file notes to the documents they cite (Obsidian, protocols §20).

Scans the Markdown knowledge-base notes in each case folder of the BartleBot folder
and, for every document the notes cite, writes a relative Markdown link:

  * a code span naming a file that exists in the case folder
        `docket/2024-01-09_Complaint.pdf`
    becomes
        [docket/2024-01-09_Complaint.pdf](docket/2024-01-09_Complaint.pdf)
    (the visible text is unchanged; only the link is added);
  * a bare dated file name (2024-01-09_Complaint.pdf, with or without a
    folder prefix) that matches exactly one file in the case folder gets the
    same treatment;
  * an existing link whose target no longer exists is repaired when exactly
    one file in the case folder has that name (moved files);
  * anything unresolved or ambiguous is reported, never guessed.

Links are relative to the note (so a whole case folder can move to
zz_closed/ without breaking them), use forward slashes, and encode spaces as
%20. #page=N fragments on existing links are kept.

Scope: every .md file in a case folder except under drafts/, templates/, and
any folder whose name starts with "_" or "." (drafts are written for Word,
which never carries links). Nothing outside case folders is touched.
Closed cases in zz_closed/ are skipped unless named with --case (links from
an active case to a closed case's documents still resolve).

Usage:
  python3 link_case_files.py "<BartleBot folder>"            # dry run, report only
  python3 link_case_files.py "<root>" --apply                  # write changes
  python3 link_case_files.py "<root>" --case Smith-v-Acme --apply
Options: --report PATH (default _system/link-reports/YYYY-MM-DD_link-report.md),
         --no-report, --no-backup.
With --apply, each changed note is first copied to
_system/link-reports/backups/<timestamp>/<case>/<path>.
"""
import argparse
import datetime
import hashlib
import os
import re
import shutil
import sys
from urllib.parse import quote, unquote

LINK_EXT = ('pdf', 'docx', 'doc', 'xlsx', 'xls', 'csv', 'msg', 'eml', 'txt',
            'md', 'pptx', 'png', 'jpg', 'jpeg', 'gif', 'mp3', 'mp4', 'm4a',
            'wav', 'mov', 'html', 'htm', 'zip', 'json', 'rtf', 'wpd')
EXT_RE = '|'.join(LINK_EXT)
SKIP_DIRS = {'drafts', 'templates', 'engagement'}

# [label](target) or [label](<target>); target may hold balanced parentheses.
LINK_RE = re.compile(
    r'(?<!!)\[(?P<label>[^\]\n]*)\]\((?:<(?P<angle>[^>\n]+)>|'
    r'(?P<plain>(?:[^()\s]|\([^()\s]*\))+))\)')
CODE_RE = re.compile(r'(?<!`)`(?P<code>[^`\n]+)`(?!`)')
TOKEN_RE = re.compile(LINK_RE.pattern + r'|' + CODE_RE.pattern)
BARE_RE = re.compile(
    r'(?<![\w/\[\(`.-])(?P<bare>(?:[A-Za-z0-9_.-]+/)*\d{4}-\d{2}-\d{2}_'
    r'[^\s|`<>\[\]()*]+?\.(?:' + EXT_RE + r'))(?=[\s|.,;:)\]*]|$)',
    re.IGNORECASE)
FILE_EXT_RE = re.compile(r'\.(?:' + EXT_RE + r')$', re.IGNORECASE)
SCHEME_RE = re.compile(r'^[a-zA-Z][a-zA-Z0-9+.-]*:')


def enc(path):
    return quote(path, safe="/-_.~()!$&'*+,;=:@")


def is_case(path):
    return os.path.isfile(os.path.join(path, '00-master-summary.md'))


def case_folders(root, only=None):
    out = []
    # Closed cases (zz_closed/) are scanned only when named with --case.
    parents = [root] + ([os.path.join(root, 'zz_closed')] if only else [])
    for parent in parents:
        if not os.path.isdir(parent):
            continue
        for name in sorted(os.listdir(parent)):
            p = os.path.join(parent, name)
            if name.startswith(('_', '.')) or not os.path.isdir(p) or not is_case(p):
                continue
            if only and name not in only:
                continue
            out.append((name, p))
    return out


def index_case(case_dir):
    """basename (lower) -> [absolute paths]; also the set of absolute paths."""
    by_name = {}
    for d, dirs, files in os.walk(case_dir):
        dirs[:] = [x for x in dirs if not x.startswith('.')]
        for f in files:
            by_name.setdefault(f.lower(), []).append(os.path.join(d, f))
    return by_name


def notes_in(case_dir):
    for d, dirs, files in os.walk(case_dir):
        rel = os.path.relpath(d, case_dir)
        dirs[:] = sorted(x for x in dirs if not x.startswith(('_', '.'))
                         and not (rel == '.' and x in SKIP_DIRS))
        for f in sorted(files):
            if f.lower().endswith('.md'):
                yield os.path.join(d, f)


_md5_cache = {}


def _sig(path):
    if path not in _md5_cache:
        h = hashlib.md5()
        with open(path, 'rb') as fh:
            for chunk in iter(lambda: fh.read(1 << 20), b''):
                h.update(chunk)
        _md5_cache[path] = (os.path.getsize(path), h.hexdigest())
    return _md5_cache[path]


def pick(matches, note_dir):
    """One match -> it. Several identical copies -> the nearest. Else None."""
    if len(matches) == 1:
        return matches[0], None
    if not matches:
        return None, 'not found'
    try:
        if len({_sig(m) for m in matches}) == 1:
            return min(matches, key=lambda m: len(os.path.relpath(m, note_dir))), None
    except OSError:
        pass
    return None, f'{len(matches)} different files share this name'


def rel_link(target, note_dir):
    return enc(os.path.relpath(target, note_dir).replace(os.sep, '/'))


class Result:
    def __init__(self):
        self.added = 0
        self.repaired = 0
        self.issues = []   # (note_rel, line_no, text, reason)
        self.changed = []  # note paths


VAULT = {'root': None}


def elided(t):
    return any(x in t for x in ('*', '\u2026', '...', '{', '<', '[', '|'))


def resolve_mention(text, note_dir, case_dir, index):
    """Resolve a path or file name written in a note to a file: relative to
    the case folder, the note, or the vault root (cross-case paths such as
    `Smith-v-Acme/docket/...`); otherwise by a unique file name in the case."""
    t = text.strip().strip('"\'')
    if ':' in t or '\\' in t or t.startswith('/') or not FILE_EXT_RE.search(t) \
            or elided(t):
        return None, None
    root = VAULT['root']
    for base in (case_dir, note_dir, root, os.path.join(root, 'zz_closed')):
        cand = os.path.normpath(os.path.join(base, t))
        if cand.startswith(root) and os.path.isfile(cand):
            return cand, None
    return pick(index.get(os.path.basename(t).lower(), []), note_dir)


def process_note(path, case_dir, index, res, case_name):
    note_dir = os.path.dirname(path)
    note_rel = os.path.relpath(path, case_dir).replace(os.sep, '/')
    try:
        with open(path, 'r', encoding='utf-8', newline='') as fh:
            original = fh.read()
    except (UnicodeDecodeError, OSError) as e:
        res.issues.append((note_rel, 0, '', f'unreadable: {e}'))
        return None
    out_lines = []
    fenced = False
    for n, line in enumerate(original.splitlines(keepends=True), 1):
        if line.lstrip().startswith(('```', '~~~')):
            fenced = not fenced
            out_lines.append(line)
            continue
        if fenced:
            out_lines.append(line)
            continue
        pieces, pos = [], 0
        for m in TOKEN_RE.finditer(line):
            pieces.append(_bare(line[pos:m.start()], note_dir, case_dir, index, res, note_rel, n))
            pieces.append(_token(m, note_dir, case_dir, index, res, note_rel, n))
            pos = m.end()
        pieces.append(_bare(line[pos:], note_dir, case_dir, index, res, note_rel, n))
        out_lines.append(''.join(pieces))
    new = ''.join(out_lines)
    return new if new != original else None


def _token(m, note_dir, case_dir, index, res, note_rel, n):
    whole = m.group(0)
    if m.group('code') is not None:
        code = m.group('code')
        if not FILE_EXT_RE.search(code.strip()):
            return whole
        target, why = resolve_mention(code, note_dir, case_dir, index)
        if target:
            res.added += 1
            return f'[{code}]({rel_link(target, note_dir)})'
        if why and why != 'not found':
            res.issues.append((note_rel, n, code, why))
        elif ':' not in code and '\\' not in code and not elided(code) \
                and not code.startswith('_system') and '/' in code:
            res.issues.append((note_rel, n, code, 'cited file not found in the case folder'))
        return whole
    # an existing link
    raw = m.group('angle') or m.group('plain')
    if SCHEME_RE.match(raw) or raw.startswith('#'):
        return whole
    target_part, _, frag = raw.partition('#')
    dec = unquote(target_part)
    if os.path.exists(os.path.normpath(os.path.join(note_dir, dec))):
        return whole
    new_target, why = pick(index.get(os.path.basename(dec).lower(), []), note_dir)
    if new_target:
        res.repaired += 1
        link = rel_link(new_target, note_dir) + (('#' + frag) if frag else '')
        return f'[{m.group("label")}]({link})'
    res.issues.append((note_rel, n, raw, 'broken link: ' + (why or 'not found')))
    return whole


def _bare(text, note_dir, case_dir, index, res, note_rel, n):
    if not text:
        return text

    def sub(m):
        name = m.group('bare')
        target, why = resolve_mention(name, note_dir, case_dir, index)
        if target:
            res.added += 1
            return f'[{name}]({rel_link(target, note_dir)})'
        if why and why != 'not found':
            res.issues.append((note_rel, n, name, why))
        return name
    return BARE_RE.sub(sub, text)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    ap.add_argument('root', help='Path to the BartleBot folder')
    ap.add_argument('--case', action='append', help='Limit to this case folder (repeatable); closed cases in zz_closed/ are skipped unless named here')
    ap.add_argument('--apply', action='store_true', help='Write changes (default: dry run)')
    ap.add_argument('--report', default=None)
    ap.add_argument('--no-report', action='store_true')
    ap.add_argument('--no-backup', action='store_true')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    VAULT['root'] = root
    if not os.path.isdir(os.path.join(root, '_system')):
        sys.exit(f'Error: {root} does not look like a BartleBot folder (no _system/).')
    now = datetime.datetime.now()
    stamp = now.strftime('%Y-%m-%d_%H%M')
    reports = os.path.join(root, '_system', 'link-reports')
    lines = [f'# Case-file link check — {now:%Y-%m-%d %H:%M}', '',
             f'Mode: {"APPLIED" if a.apply else "dry run (nothing written)"}. '
             'Protocols §20. Unresolved items are left as written; fix the note '
             'or file the document, then re-run.', '']
    totals = [0, 0, 0, 0]
    cases = case_folders(root, set(a.case) if a.case else None)
    if a.case and not cases:
        sys.exit(f'Error: no case folder named {a.case}.')
    for name, cdir in cases:
        index = index_case(cdir)
        res = Result()
        for note in notes_in(cdir):
            new = process_note(note, cdir, index, res, name)
            if new is None:
                continue
            res.changed.append(note)
            if a.apply:
                if not a.no_backup:
                    bk = os.path.join(reports, 'backups', stamp, name,
                                      os.path.relpath(note, cdir))
                    os.makedirs(os.path.dirname(bk), exist_ok=True)
                    shutil.copy2(note, bk)
                with open(note, 'w', encoding='utf-8', newline='') as fh:
                    fh.write(new)
        totals[0] += res.added
        totals[1] += res.repaired
        totals[2] += len(res.changed)
        totals[3] += len(res.issues)
        lines.append(f'## {name}')
        lines.append(f'Links added: {res.added}; repaired: {res.repaired}; '
                     f'notes changed: {len(res.changed)}; unresolved: {len(res.issues)}')
        if res.issues:
            lines += ['', '| Note | Line | Cited as | Problem |', '|---|---|---|---|']
            for nr, ln, txt, why in res.issues:
                txt = txt.replace('|', '\\|')
                lines.append(f'| {nr} | {ln} | `{txt}` | {why} |')
        lines.append('')
    summary = (f'TOTAL — cases: {len(cases)}; links added: {totals[0]}; repaired: '
               f'{totals[1]}; notes changed: {totals[2]}; unresolved: {totals[3]}')
    lines.insert(4, summary + '\n')
    print(summary)
    if not a.no_report:
        rp = a.report or os.path.join(reports, f'{now:%Y-%m-%d}_link-report'
                                      f'{"" if a.apply else "_dry-run"}.md')
        os.makedirs(os.path.dirname(rp), exist_ok=True)
        with open(rp, 'w', encoding='utf-8') as fh:
            fh.write('\n'.join(lines) + '\n')
        print(f'Report: {rp}')


if __name__ == '__main__':
    main()
