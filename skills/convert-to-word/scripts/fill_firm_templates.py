#!/usr/bin/env python3
"""Fill the plugin's generic Word templates with the firm's details.

Reads <BartleBot folder>/_system/firm-settings.md (YAML front matter + the People
table) and writes filled copies of the plugin's templates into the firm's
_system/templates/ folder:

  - every court, discovery, correspondence, and internal template that carries
    firm placeholders ({Firm Name}, {Counsel}, {Signing Attorney}, ...), under
    the same file name (in "Answer - Texas.dotx" each attorney's name is followed
    by "State Bar No." and the Texas number from the People table);
  - one letterhead per attorney: "<Initials> Letterhead.dotx";
  - the three fee agreements (class: POA and Contingent Fee Agreement.dotx;
    Individual Contingent Fee Agreement.dotx; Hourly Fee Agreement.dotx, whose
    rate schedule is built from the People table's Title and Hourly rate).

An existing file in _system/templates/ is never overwritten — the firm's own
template always wins. Document-level placeholders ({Case No.}, {BODY},
{Defendant}, ...) are left for convert-to-word to fill per document.

Usage:
  python3 -I -B fill_firm_templates.py "<BartleBot folder>" [--dry-run] [--only "<file name>"]
Prints one line per template and a JSON summary; exit 1 on a settings error.
"""
import argparse
import json
import os
import re
import sys
import zipfile
from xml.sax.saxutils import escape

sys.dont_write_bytecode = True

HERE = os.path.dirname(os.path.abspath(__file__))
PLUGIN = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
TEMPLATE_DIRS = [os.path.join(PLUGIN, 'references', 'templates'),
                 os.path.join(PLUGIN, 'skills', 'fee-agreement', 'references', 'templates')]

STATES = {'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'California',
          'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware', 'DC': 'the District of Columbia',
          'FL': 'Florida', 'GA': 'Georgia', 'HI': 'Hawaii', 'ID': 'Idaho', 'IL': 'Illinois',
          'IN': 'Indiana', 'IA': 'Iowa', 'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiana',
          'ME': 'Maine', 'MD': 'Maryland', 'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota',
          'MS': 'Mississippi', 'MO': 'Missouri', 'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada',
          'NH': 'New Hampshire', 'NJ': 'New Jersey', 'NM': 'New Mexico', 'NY': 'New York',
          'NC': 'North Carolina', 'ND': 'North Dakota', 'OH': 'Ohio', 'OK': 'Oklahoma', 'OR': 'Oregon',
          'PA': 'Pennsylvania', 'RI': 'Rhode Island', 'SC': 'South Carolina', 'SD': 'South Dakota',
          'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah', 'VT': 'Vermont', 'VA': 'Virginia',
          'WA': 'Washington', 'WV': 'West Virginia', 'WI': 'Wisconsin', 'WY': 'Wyoming'}

FIRM_KEYS = {'firm name', 'firm short name', 'firm street', 'firm city, state zip', 'firm phone',
             'firm fax', 'firm website', 'firm email', 'firm county and city', 'counsel',
             'signing attorney', 'attorney name', 'attorney email', 'attorney licensure',
             'attorney initials', 'typist initials', 'firm state', 'firm county',
             'contingency percentage', 'appeal percentage'}


def load_settings(root):
    path = os.path.join(root, '_system', 'firm-settings.md')
    if not os.path.exists(path):
        sys.exit(f'Error: {path} not found — run /bartlebot:setup first.')
    text = open(path, encoding='utf-8').read()
    m = re.match(r'---\n(.*?)\n---\n', text, re.S)
    if not m:
        sys.exit('Error: firm-settings.md has no YAML front matter.')
    try:
        import yaml
        cfg = yaml.safe_load(m.group(1)) or {}
    except ImportError:
        sys.exit('Error: PyYAML is not installed (pip install pyyaml).')
    people = []
    rows = [l for l in text[m.end():].splitlines() if l.startswith('|')]
    if rows:
        head = [c.strip().lower() for c in rows[0].strip('|').split('|')]
        for l in rows[2:]:
            cells = [c.strip() for c in l.strip('|').split('|')]
            if len(cells) == len(head):
                people.append(dict(zip(head, cells)))
    return cfg, people


def unknown(v):
    return v is None or str(v).strip() in ('', '{verify}')


def bars(person):
    out = {}
    for part in re.split(r'[;,]', person.get('bar admissions', '')):
        mm = re.match(r'\s*([A-Z]{2})\s+([\w-]+)', part)
        if mm:
            out[mm.group(1)] = mm.group(2)
    return out


def licensure(person):
    names = [STATES.get(st, st) for st in bars(person)]
    if not names:
        return None
    if len(names) == 1:
        return f'Licensed to Practice in {names[0]}'
    return 'Licensed to Practice in ' + ', '.join(names[:-1]) + ' and ' + names[-1]


def is_california(name):
    return name.startswith('CA ') or ' - CAND' in name or ' - CACD' in name


def is_texas(name):
    return ' - Texas' in name


def values_for(cfg, people, signer, owner, fee_signer):
    f = cfg.get('firm', {}) or {}
    t = cfg.get('templates', {}) or {}
    v = {
        'firm name': f.get('name'), 'firm short name': f.get('short_name'),
        'firm street': f.get('street'), 'firm city, state zip': f.get('city_state_zip'),
        'firm phone': f.get('phone'), 'firm fax': f.get('fax'), 'firm website': f.get('website'),
        'firm email': f.get('email'), 'firm county and city': f.get('office_county_city'),
        'typist initials': t.get('typist_initials'),
        'firm state': f.get('state'), 'firm county': f.get('county'),
        'contingency percentage': (cfg.get('fees', {}) or {}).get('contingency'),
        'appeal percentage': (cfg.get('fees', {}) or {}).get('contingency_after_appeal'),
    }
    if signer:
        v['signing attorney'] = signer.get('name')
    if owner:
        v['attorney name'] = owner.get('name')
        v['attorney email'] = owner.get('email')
        v['attorney licensure'] = licensure(owner)
        v['attorney initials'] = owner.get('initials')
    if fee_signer:
        v['fee signer'] = fee_signer.get('name')
    return {k: x for k, x in v.items() if not unknown(x)}


def counsel_lines(cfg, people, california, texas=False):
    """Counsel block lines. California templates put the bar number beside the name;
    Texas state-court templates put "State Bar No. <number>" on the line below it."""
    order = (cfg.get('templates', {}) or {}).get('counsel_block') or []
    by_init = {p.get('initials'): p for p in people}
    lines = []
    for ini in order:
        p = by_init.get(ini)
        if not p:
            continue
        name = p.get('name')
        ca = bars(p).get('CA')
        lines.append(f'{name} (State Bar No. {ca})' if california and ca else name)
        tx = bars(p).get('TX')
        if texas and tx:
            lines.append(f'State Bar No. {tx}')
        if not unknown(p.get('email')):
            lines.append(p.get('email'))
    return lines


RUN_COUNSEL = re.compile(r'(<w:r\b[^>]*>)((?:(?!</w:r>).)*?)<w:t(?: [^>]*)?>\{Counsel\}</w:t></w:r>', re.S)
PH = re.compile(r'\{([^{}<>]+)\}')
BAR_LINE = re.compile(r'<w:r\b[^>]*>(?:(?!</w:r>).)*?<w:t(?: [^>]*)?>State Bar No\. \{number\}</w:t></w:r>', re.S)


RATE_P = re.compile(r'<w:p\b(?:(?!</w:p>).)*?\{Timekeeper\}(?:(?!</w:p>).)*?</w:p>', re.S)


def rate_rows(people):
    rows = []
    for p in people:
        rate = p.get('hourly rate', '')
        if unknown(rate) or rate in ('—', '-'):
            continue
        rate = rate if rate.startswith('$') else '$' + rate
        rows.append((p.get('name'), p.get('title', '') if not unknown(p.get('title')) else '', rate))
    return rows


def fill_xml(xml, vals, counsel, poa=False, rates=None):
    open_keys = set()
    if rates:
        def clone(m):
            out = []
            for name, title, rate in rates:
                para = m.group(0).replace('{Timekeeper}', escape(name))
                para = para.replace(' ({Position})', f' ({escape(title)})' if title else '')
                para = para.replace('{Rate}', escape(rate))
                out.append(para)
            return ''.join(out)
        xml = RATE_P.sub(clone, xml)
    elif RATE_P.search(xml):
        open_keys.add('Timekeeper')

    def expand(m):
        if not counsel:
            open_keys.add('Counsel'); return m.group(0)
        rstart, inner = m.group(1), m.group(2)
        rpr = re.search(r'<w:rPr>.*?</w:rPr>', inner, re.S)
        rpr = rpr.group(0) if rpr else ''
        out = []
        for i, line in enumerate(counsel):
            out.append(f'{rstart}{rpr}{"<w:br/>" if i else ""}<w:t xml:space="preserve">{escape(line)}</w:t></w:r>')
        return ''.join(out)
    xml = RUN_COUNSEL.sub(expand, xml)
    if counsel:
        # A Texas template shows "State Bar No. {number}" under {Counsel}; the filled
        # block carries each attorney's number, so the placeholder line is dropped.
        xml = BAR_LINE.sub('', xml)

    def in_t(m):
        body = m.group(2)

        def rep(pm):
            key = pm.group(1)
            k = key.lower()
            if k not in FIRM_KEYS or k == 'counsel':
                return pm.group(0)
            if poa and k == 'signing attorney':
                k = 'fee signer'
            if k not in vals:
                open_keys.add(key); return pm.group(0)
            val = str(vals[k])
            if any(c.isalpha() for c in key) and key.upper() == key:
                val = val.upper()
            return escape(val)
        return m.group(1) + PH.sub(rep, body) + m.group(3)
    xml = re.sub(r'(<w:t(?: [^>]*)?>)([^<]*)(</w:t>)', in_t, xml)
    if 'typist initials' not in vals:
        xml = xml.replace('/{Typist Initials}', '')
        open_keys.discard('Typist Initials')
    return xml, open_keys


def fill_file(src, dst, vals, counsel, poa=False, rates=None):
    zin = zipfile.ZipFile(src)
    open_all = set()
    with zipfile.ZipFile(dst, 'w', zipfile.ZIP_DEFLATED) as zo:
        for it in zin.infolist():
            data = zin.read(it.filename)
            if re.match(r'word/(document|header\d*|footer\d*)\.xml$', it.filename):
                xml, ok = fill_xml(data.decode('utf-8'), vals, counsel, poa, rates)
                open_all |= ok
                data = xml.encode('utf-8')
            zo.writestr(it, data)
    return sorted(open_all)


def has_firm_placeholders(path):
    z = zipfile.ZipFile(path)
    for n in z.namelist():
        if re.match(r'word/(document|header\d*|footer\d*)\.xml$', n):
            for key in PH.findall(re.sub(r'<[^>]+>', '', z.read(n).decode('utf-8', 'replace'))):
                if key.lower() in FIRM_KEYS:
                    return True
    return False


def main():
    ap = argparse.ArgumentParser(description='Fill the plugin templates with the firm settings.')
    ap.add_argument('root')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--only', action='append', help='fill only this template (output file name); repeatable')
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    if not os.path.isdir(os.path.join(root, '_system')):
        sys.exit(f'Error: {root} does not look like a BartleBot folder (no _system/).')
    cfg, people = load_settings(root)
    t = cfg.get('templates', {}) or {}
    by_init = {p.get('initials'): p for p in people}
    signer = by_init.get(t.get('default_signer'))
    fee_signer = by_init.get(t.get('fee_agreement_signer')) or signer
    attorneys = [p for p in people if p.get('role', '').lower() == 'attorney' and not unknown(p.get('name'))]
    out_dir = os.path.join(root, (t.get('folder') or '_system/templates'))
    os.makedirs(out_dir, exist_ok=True)
    summary = {'written': [], 'skipped_existing': [], 'open_placeholders': {}}
    jobs = []
    for d in TEMPLATE_DIRS:
        for name in sorted(os.listdir(d)):
            src = os.path.join(d, name)
            if not name.endswith(('.dotx', '.docx')) or not has_firm_placeholders(src):
                continue
            if name == 'Letterhead.dotx':
                for p in attorneys:
                    jobs.append((src, f"{p.get('initials')} Letterhead.dotx", p))
            else:
                jobs.append((src, name, signer))
    for src, name, owner in jobs:
        if a.only and name not in a.only:
            continue
        dst = os.path.join(out_dir, name)
        if os.path.exists(dst):
            summary['skipped_existing'].append(name)
            print(f'{name}: kept the firm\'s existing file')
            continue
        vals = values_for(cfg, people, signer, owner, fee_signer)
        counsel = counsel_lines(cfg, people, is_california(name), is_texas(name))
        if a.dry_run:
            print(f'{name}: would write'); summary['written'].append(name); continue
        left = fill_file(src, dst, vals, counsel, poa='Fee Agreement' in name, rates=rate_rows(people))
        summary['written'].append(name)
        if left:
            summary['open_placeholders'][name] = left
        print(f'{name}: written' + (f' (still open: {", ".join(left)})' if left else ''))
    print(json.dumps(summary, ensure_ascii=False))


if __name__ == '__main__':
    main()
