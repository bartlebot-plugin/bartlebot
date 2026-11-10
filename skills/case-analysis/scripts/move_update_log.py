#!/usr/bin/env python3
"""Move each master summary's Update Log into the case's own 09-update-log.md.

Usage:
    python3 -I -B move_update_log.py <BartleBot folder> [--case <folder>]... [--dry-run]

The master summary (00-master-summary.md) is loaded for every task on a case,
so it must stay short. A running update log at its foot grows without limit.
This script moves that log, unchanged, into 09-update-log.md in the same case
folder (newest entries stay first) and leaves a one-line link in its place.
Nothing is deleted: the full pre-move summary is saved in the case's _archive/
folder. Cases whose summary has no Update Log are left alone. Closed cases
under zz_closed/ are skipped unless named with --case.
"""
import datetime
import os
import re
import sys

LINK = '**Update log:** [09-update-log.md](09-update-log.md)'
HEAD = ('# Update Log\n\n'
        '*Running log of changes to the master summary and of work on this case, newest first. '
        'It is kept out of `00-master-summary.md` so that file stays short. Not loaded unless a task needs the history.*\n\n')


def words(s):
    return len(s.split())


def process(case_dir, dry):
    src = os.path.join(case_dir, '00-master-summary.md')
    if not os.path.isfile(src):
        return None
    text = open(src, encoding='utf-8').read()
    m = re.search(r'(?m)^(#{1,4}) *Update Log *$', text)
    if not m:
        return (os.path.basename(case_dir), words(text), 0, 'no update log')
    level = len(m.group(1))
    rest = text[m.end():]
    nxt = re.search(r'(?m)^#{1,%d} ' % level, rest)       # a later heading of the same or higher level
    log = rest[:nxt.start()] if nxt else rest
    tail = rest[nxt.start():] if nxt else ''
    entries = log.strip('\n')
    if not entries.strip():
        return (os.path.basename(case_dir), words(text), 0, 'empty log')
    new_summary = text[:m.start()].rstrip('\n') + '\n\n' + LINK + '\n' + (('\n' + tail) if tail else '')
    dst = os.path.join(case_dir, '09-update-log.md')
    if os.path.isfile(dst):
        old = open(dst, encoding='utf-8').read().rstrip('\n')
        body = old.split('\n\n', 2)[2] if old.startswith('# Update Log') and old.count('\n\n') >= 2 else old
        new_log = HEAD + entries + '\n' + body + '\n'
    else:
        new_log = HEAD + entries + '\n'
    if not dry:
        arch = os.path.join(case_dir, '_archive')
        os.makedirs(arch, exist_ok=True)
        stamp = datetime.date.today().isoformat()
        with open(os.path.join(arch, '00-master-summary_before-log-move_%s.md' % stamp), 'w', encoding='utf-8', newline='') as f:
            f.write(text)
        with open(dst, 'w', encoding='utf-8', newline='') as f:
            f.write(new_log)
        with open(src, 'r+', encoding='utf-8', newline='') as f:      # in place (sync-folder safe)
            f.seek(0)
            f.write(new_summary)
            f.truncate()
    return (os.path.basename(case_dir), words(text), words(new_summary), 'moved %d words' % words(entries))


def main():
    args = sys.argv[1:]
    dry = '--dry-run' in args
    cases = [args[i + 1] for i, a in enumerate(args) if a == '--case' and i + 1 < len(args)]
    pos = [a for i, a in enumerate(args) if not a.startswith('--') and (i == 0 or args[i - 1] != '--case')]
    if len(pos) != 1:
        sys.exit(__doc__)
    root = pos[0]
    names = cases or sorted(d for d in os.listdir(root)
                            if os.path.isdir(os.path.join(root, d)) and not d.startswith(('_', '.')) and d != 'zz_closed')
    for n in names:
        r = process(os.path.join(root, n), dry)
        if r:
            print('%-28s %5d -> %5d words  (%s)' % (r[0], r[1], r[2] or r[1], r[3]))
    print('dry run; nothing written' if dry else 'done; originals saved in each case\'s _archive/')


if __name__ == '__main__':
    main()
