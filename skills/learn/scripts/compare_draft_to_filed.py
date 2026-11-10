#!/usr/bin/env python3
"""Compare a drafted brief with the version counsel filed, paragraph by paragraph.

Usage:
    python3 -I -B compare_draft_to_filed.py <draft> <filed> <report.txt>

<draft> and <filed> may each be .md, .txt, or .docx (tracked changes in a .docx
are read as accepted). The report lists every draft paragraph that counsel
edited, with a word-level diff ([-removed-] {+added+}), every draft paragraph
with no counterpart in the filed version (DROPPED), and every filed paragraph
with no counterpart in the draft (ADDED). A summary line goes to stderr.

The report is working material for building before-and-after style pairs. It
contains the firm's work product; keep it in the firm's own folder.
"""
import difflib
import re
import sys
import zipfile


def _docx_paragraphs(path):
    xml = zipfile.ZipFile(path).read('word/document.xml').decode('utf-8', 'replace')
    out = []
    for p in re.findall(r'<w:p[ >].*?</w:p>', xml, flags=re.S):
        p = re.sub(r'<w:del\b.*?</w:del>', '', p, flags=re.S)
        p = re.sub(r'<w:tab/>', ' ', p)
        text = ''.join(re.findall(r'<w:t(?:\s[^>]*)?>([^<]*)</w:t>', p))
        for a, b in (('&amp;', '&'), ('&lt;', '<'), ('&gt;', '>'), ('&quot;', '"'), ('&apos;', "'")):
            text = text.replace(a, b)
        out.append(text)
    return out


def paragraphs(path):
    low = path.lower()
    if low.endswith('.docx'):
        ps = _docx_paragraphs(path)
    else:
        ps = re.split(r'\n\s*\n', open(path, encoding='utf-8', errors='replace').read())
    ps = [re.sub(r'\s+', ' ', x).strip() for x in ps]
    if low.endswith('.md'):
        ps = [re.sub(r'\*\*?|^#+\s*|\{P\}|\{S\}', '', x).replace('---', '—').replace('--', '–') for x in ps]
    table = {'“': '"', '”': '"', '’': "'", '‘': "'", ' ': ' '}
    ps = [''.join(table.get(c, c) for c in x) for x in ps]
    return [x for x in ps if x]


def word_diff(a, b):
    A, B, out = a.split(' '), b.split(' '), []
    for op, i1, i2, j1, j2 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == 'equal':
            out.append(' '.join(A[i1:i2]))
        else:
            if i2 > i1:
                out.append('[-' + ' '.join(A[i1:i2]) + '-]')
            if j2 > j1:
                out.append('{+' + ' '.join(B[j1:j2]) + '+}')
    return ' '.join(out)


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    draft, filed = paragraphs(sys.argv[1]), paragraphs(sys.argv[2])
    used, out = set(), []
    stats = {'unchanged': 0, 'edited': 0, 'dropped': 0}
    for i, x in enumerate(draft):
        best = (0.0, None)
        for j, y in enumerate(filed):
            if abs(len(x) - len(y)) > max(len(x), len(y)) * 0.75:
                continue
            sm = difflib.SequenceMatcher(None, x, y, autojunk=False)
            if sm.quick_ratio() > best[0]:
                r = sm.ratio()
                if r > best[0]:
                    best = (r, j)
        r, j = best
        if r >= 0.985:
            stats['unchanged'] += 1
            used.add(j)
        elif r >= 0.45:
            stats['edited'] += 1
            used.add(j)
            if len(x) > 60:
                out.append('### EDIT draft %d -> filed %d (similarity %.2f)\n%s\n' % (i, j, r, word_diff(x, filed[j])))
        else:
            stats['dropped'] += 1
            if len(x) > 80:
                out.append('### DROPPED draft %d\n%s\n' % (i, x))
    added = [(j, y) for j, y in enumerate(filed) if j not in used and len(y) > 120]
    for j, y in added:
        out.append('### ADDED filed %d\n%s\n' % (j, y))
    with open(sys.argv[3], 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))
    print('draft paragraphs: %(unchanged)d unchanged, %(edited)d edited, %(dropped)d dropped' % stats
          + '; filed paragraphs with no counterpart: %d' % len(added), file=sys.stderr)


if __name__ == '__main__':
    main()
