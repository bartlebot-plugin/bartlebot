#!/usr/bin/env python3
"""Split a firm's _system/protocols.md into a short index plus topic files.

Usage:
    python3 -I -B split_protocols.py <path to _system folder> [--dry-run]

A long protocols file costs context on every task that consults it. This script
moves the long sections into _system/protocols/<file>.md and leaves in
_system/protocols.md the short sections every task needs, with a contents table
that says where each numbered section now lives. Section numbers do not change,
so every reference such as "protocols section 11" still resolves through the index.

Safe to run on a file a firm has customized: it splits on the "## N. Title"
headings actually present, moves only the sections listed in MOVE, and keeps
everything else (including sections it does not recognize) in the index.
It writes a backup (protocols.before-split.md) first and refuses to run twice.
"""
import os
import re
import sys

MARKER = '<!-- bartlebot:protocols-index -->'

# section number -> topic file (sections not listed stay in the index)
MOVE = {
    1: '01-directory-structure.md',
    4: '04-document-intake.md', 5: '04-document-intake.md',
    6: '06-deadlines-and-tasks.md', 12: '06-deadlines-and-tasks.md',
    11: '11-calendaring.md',
    13: '13-plugin-build-audit.md',
    14: '14-filings.md', 15: '14-filings.md', 16: '14-filings.md',
    17: '17-tagging-and-views.md',
    19: '19-closing-a-case.md',
    20: '20-links.md',
}

TASKS = [
    ('Any work on a case', [2, 3]),
    ('Filing a new document or processing the inbox', [1, 4, 5, 17, 20]),
    ('Deadlines, hearings, and calendar entries', [6, 11]),
    ('Tasks', [12]),
    ('Drafting or assembling a court filing', [14, 15, 22]),
    ('Appellate record cites', [16]),
    ('Chronology and docket views', [17]),
    ('Prospective clients, new cases, closing a case', [18, 9, 19]),
    ('Class, collective, and representative actions', [7]),
    ('Plaintiff-side or defense-side posture', [8]),
    ('More than one case', [10]),
    ('Several people sharing the folder', [21]),
    ('Building or installing the plugin', [13]),
]


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    dry = '--dry-run' in sys.argv
    if len(args) != 1:
        sys.exit(__doc__)
    system = args[0]
    src = os.path.join(system, 'protocols.md')
    text = open(src, encoding='utf-8').read()
    if MARKER in text:
        sys.exit('protocols.md is already an index; nothing to do.')

    parts = re.split(r'(?m)^(?=## )', text)
    head, sections = parts[0], parts[1:]
    numbered, keep_other = {}, []
    order = []
    for s in sections:
        m = re.match(r'## (\d+)\. (.*)', s)
        if m:
            n = int(m.group(1))
            numbered[n] = (m.group(2).strip(), s.rstrip('\n') + '\n')
            order.append(n)
        elif s.startswith('## Contents'):
            continue                      # regenerated below
        else:
            keep_other.append(s.rstrip('\n') + '\n')

    files = {}
    for n in order:
        if n in MOVE:
            files.setdefault(MOVE[n], []).append(n)

    def where(n):
        return '`protocols/%s`' % MOVE[n] if n in MOVE else 'below'

    lines = [MARKER, '',
             '## Contents: where each section is',
             '',
             'This file is the index. It holds the short sections every task needs. The longer sections are in the '
             '`_system/protocols/` folder beside it. Section numbers are permanent: a reference to "protocols §11" '
             'means section 11, wherever it is kept. Find your task, open the file named for each section you need, '
             'and read that section in full. To change a section, edit the file that holds it.',
             '',
             '| Task | Sections |', '|---|---|']
    for task, nums in TASKS:
        cells = ['§%d %s (%s)' % (n, numbered[n][0], where(n)) for n in nums if n in numbered]
        if cells:
            lines.append('| %s | %s |' % (task, ' · '.join(cells)))
    listed = {n for _, nums in TASKS for n in nums}
    extra = [n for n in order if n not in listed]
    if extra:
        lines.append('| Other | %s |' % ' · '.join('§%d %s (%s)' % (n, numbered[n][0], where(n)) for n in extra))
    lines.append('')

    index = head.rstrip('\n') + '\n\n' + '\n'.join(lines) + '\n'
    index += ''.join(s + '\n' for s in keep_other)
    index += ''.join(numbered[n][1] + '\n' for n in order if n not in MOVE)
    index = index.rstrip('\n') + '\n'

    out = {}
    for fname, nums in files.items():
        title = ' and '.join('§%d' % n for n in nums)
        body = '# Protocols %s\n\n*Part of the firm protocols. Index: `_system/protocols.md`.*\n\n' % title
        body += '\n'.join(numbered[n][1] for n in nums)
        out[fname] = body.rstrip('\n') + '\n'

    print('index: %d bytes (was %d)' % (len(index.encode()), len(text.encode())))
    for fname in sorted(out):
        print('protocols/%s: %d bytes (sections %s)' % (fname, len(out[fname].encode()), ', '.join(map(str, files[fname]))))
    moved_bytes = sum(len(numbered[n][1].encode()) for n in order if n in MOVE)
    kept = sum(len(numbered[n][1].encode()) for n in order if n not in MOVE)
    print('sections moved: %d bytes; sections kept in index: %d bytes; numbered sections found: %d' % (moved_bytes, kept, len(order)))
    if dry:
        return
    with open(os.path.join(system, 'protocols.before-split.md'), 'w', encoding='utf-8', newline='') as f:
        f.write(text)
    os.makedirs(os.path.join(system, 'protocols'), exist_ok=True)
    for fname, body in out.items():
        with open(os.path.join(system, 'protocols', fname), 'w', encoding='utf-8', newline='') as f:
            f.write(body)
    with open(src, 'r+', encoding='utf-8', newline='') as f:   # write in place (sync-folder safe)
        f.seek(0)
        f.write(index)
        f.truncate()
    print('done; backup at protocols.before-split.md')


if __name__ == '__main__':
    main()
