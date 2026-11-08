#!/usr/bin/env python3
"""Build the standing Docket and Chronology page in each case folder.

For every case folder in the BartleBot folder (a folder holding 00-master-summary.md,
including zz_closed/ cases only when named with --case), renders the case's
tagged 02-chronology.md and 07-procedural-history.md into one self-contained
HTML page:

    <Case>/_Docket and Chronology.html   (top level; the underscore sorts it above the numbered files)

The page is the same filterable view the case-view skill builds (both tabs,
no preset filters), stored locally so privileged material never leaves the
firm's storage: no claude.ai publish, and no web fonts or other network loads
(the Google Fonts link in the template is stripped; the page uses system
fonts). Each entry's source links open the cited file (notes open in Obsidian).
The Markdown files stay the source of truth; the page says the date it was
built. A page is rewritten only when its data changed. A page left at an old
location is reported so it can be removed.

Usage:
  python3 build_case_views.py "<BartleBot folder>"                 # all active cases
  python3 build_case_views.py "<root>" --case Smith-v-Acme
Prints one line per case and a JSON summary; exit 1 on an error.
"""
import argparse
import datetime
import importlib.util
import json
import os
import re
import sys

sys.dont_write_bytecode = True   # never leave __pycache__ in the Dropbox folder

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATE = os.path.join(HERE, '..', 'view-template.html')
if not os.path.exists(TEMPLATE):            # runtime copy in _system/scripts/case-view/
    TEMPLATE = os.path.join(HERE, 'view-template.html')

_spec = importlib.util.spec_from_file_location('build_view', os.path.join(HERE, 'build_view.py'))
bv = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(bv)

FONT_LINK_RE = re.compile(r'<link[^>]+fonts\.(?:googleapis|gstatic)\.com[^>]*>\s*', re.I)
VIEW_JSON_RE = re.compile(r'const VIEW = (\{.*?\});\n', re.S)


def cases(root, only):
    out = []
    parents = [root] + ([os.path.join(root, 'zz_closed')] if only else [])
    for parent in parents:
        if not os.path.isdir(parent):
            continue
        for name in sorted(os.listdir(parent)):
            p = os.path.join(parent, name)
            if name.startswith(('_', '.')) or not os.path.isfile(os.path.join(p, '00-master-summary.md')):
                continue
            if only and name not in only:
                continue
            out.append((name, p))
    return out


def vault_name(root):
    """vault.name from _system/firm-settings.md, else the folder's own name."""
    try:
        text = open(os.path.join(root, '_system', 'firm-settings.md'), encoding='utf-8').read()
        m = re.search(r'^vault:\s*\n\s+name:\s*"?([^"#\n]+?)"?\s*(?:#.*)?$', text, re.M)
        if m:
            return m.group(1).strip()
    except OSError:
        pass
    return os.path.basename(os.path.abspath(root))


def build(case_dir, name, tpl, vault=''):
    chron, chron_tagged, legend = [], False, {'issues': {}, 'witnesses': {}}
    docket, docket_tagged, files = [], False, []
    cp = os.path.join(case_dir, '02-chronology.md')
    dp = os.path.join(case_dir, '07-procedural-history.md')
    if os.path.exists(cp):
        t = open(cp, encoding='utf-8').read()
        chron, chron_tagged = bv.parse_chron(t)
        legend = bv.parse_legend(t)
        files.append('02-chronology.md')
    if os.path.exists(dp):
        t = open(dp, encoding='utf-8').read()
        docket, docket_tagged = bv.parse_docket(t)
        files.append('07-procedural-history.md')
        dwarn = bv.docket_warning(t, docket)
    else:
        dwarn = None
    if not chron and not docket:
        return None, 'no chronology or docket rows' + (f' ({dwarn})' if dwarn else '')
    for r in chron:
        for s in r['issues']:
            legend['issues'].setdefault(s, {'label': s, 'desc': ''})
        for s in r['witnesses']:
            legend['witnesses'].setdefault(s, {'label': s, 'desc': ''})
    warnings = []
    if chron and not chron_tagged:
        warnings.append('02-chronology.md has no Issues/Witnesses columns (untagged)')
    if docket and not docket_tagged:
        warnings.append('07-procedural-history.md has no Category column (untagged)')
    if dwarn:
        warnings.append(dwarn)
    view = {
        'case': bv.case_meta(case_dir),
        'title': 'Docket and Chronology',
        'subtitle': 'Standing view of 02-chronology.md and 07-procedural-history.md. '
                    'The Markdown files are the source of truth.',
        'generated': datetime.date.today().isoformat(),
        'sourceFiles': files,
        'preset': {'dataset': 'docket' if docket else 'chron', 'categories': [], 'issues': [],
                   'witnesses': [], 'filedBy': [], 'from': '', 'to': '', 'hot': False,
                   'q': '', 'sort': None},
        'legend': legend, 'chron': chron, 'docket': docket, 'warnings': warnings,
        'link': {'base': '', 'vault': vault},
    }
    short = view['case'].get('shortName') or name
    html = tpl.replace('{{PAGE_TITLE}}', f'{short} — Docket and Chronology') \
              .replace('{{VIEW_JSON}}', json.dumps(view, ensure_ascii=False).replace('</', '<\\/'))
    if '{{' in html:
        return None, 'unreplaced template token'
    return (html, view, len(chron), len(docket), warnings), None


def same_data(path, view):
    """True if the existing page holds the same data (ignoring the build date)."""
    try:
        old = open(path, encoding='utf-8').read()
    except OSError:
        return False
    m = VIEW_JSON_RE.search(old)
    if not m:
        return False
    try:
        ov = json.loads(m.group(1).replace('<\\/', '</'))
    except ValueError:
        return False
    a = dict(ov); b = dict(view)
    a.pop('generated', None); b.pop('generated', None)
    return a == b


def main():
    ap = argparse.ArgumentParser(description='Build each case\'s local Docket and Chronology page.')
    ap.add_argument('root')
    ap.add_argument('--case', action='append')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if not os.path.isdir(os.path.join(root, '_system')):
        sys.exit(f'Error: {root} does not look like a BartleBot folder (no _system/).')
    tpl = FONT_LINK_RE.sub('', open(TEMPLATE, encoding='utf-8').read())
    if 'fonts.googleapis' in tpl or 'fonts.gstatic' in tpl:
        sys.exit('Error: template still loads web fonts.')
    found = cases(root, set(a.case) if a.case else None)
    if a.case and not found:
        sys.exit(f'Error: no case folder named {a.case}.')
    vault = vault_name(root)
    summary = {'written': [], 'unchanged': [], 'skipped': {}, 'warnings': {}, 'old_location': []}
    for name, cdir in found:
        res, err = build(cdir, name, tpl, vault)
        if err:
            summary['skipped'][name] = err
            print(f'{name}: skipped ({err})')
            continue
        html, view, nc, nd, warns = res
        out = os.path.join(cdir, '_Docket and Chronology.html')
        for old in (os.path.join(cdir, 'views', f'{name} - Chronology and Docket.html'),
                    os.path.join(cdir, f'{name} - Chronology and Docket.html'),
                    os.path.join(cdir, '00 Chronology and Docket.html'),
                    os.path.join(cdir, '_Chronology and Docket.html')):
            if os.path.exists(old):
                summary['old_location'].append(os.path.relpath(old, root))
        if warns:
            summary['warnings'][name] = warns
        if same_data(out, view):
            summary['unchanged'].append(name)
            print(f'{name}: unchanged ({nc} chronology, {nd} docket)')
            continue
        with open(out, 'w', encoding='utf-8') as fh:
            fh.write(html)
        summary['written'].append(name)
        print(f'{name}: written ({nc} chronology, {nd} docket)' + (f'; {"; ".join(warns)}' if warns else ''))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
