#!/usr/bin/env python3
"""Apply the self-numbering discovery styles to a converted set of written discovery.

Usage: python3 discovery_styles.py input.docx [output.docx]

For each body paragraph that opens with a typed label ("REQUEST FOR PRODUCTION NO. 7:",
"SPECIAL INTERROGATORY NO. 3:", "INTERROGATORY NO. 3:", "REQUEST FOR ADMISSION NO. 12:",
or "REQUEST NO. 4:" / "REQUEST No. 4:"), the script removes the typed label and sets the
paragraph to the RFP, Rog, or RFA style, which prints the label and number itself. Requests
are therefore numbered consecutively in document order, whatever numbers the draft carried.
Level-2 headings in the body become the Title style (centered, unnumbered).
It prints what it changed and lists every typed cross-reference left in the text
("Interrogatory No. 11"), because those numbers must be checked by hand.
"""
import re, sys, zipfile, shutil
from lxml import etree
W='http://schemas.openxmlformats.org/wordprocessingml/2006/main'
def q(t): return '{%s}%s'%(W,t)
LABEL=re.compile(r'^\s*(REQUEST FOR PRODUCTION(?: OF DOCUMENTS)?|SPECIAL INTERROGATORY|INTERROGATORY|REQUEST FOR ADMISSION|REQUEST)\s+N[Oo]\.?\s*\d+\s*[:.]\s*')
XREF=re.compile(r'(?:Special )?(?:Interrogatory|Request for Production|Request for Admission|Request)\s+No\.\s*\d+')
def style_for(label, default):
    l=label.upper()
    if 'INTERROGATORY' in l: return 'Rog'
    if 'ADMISSION' in l: return 'RFA'
    if 'PRODUCTION' in l: return 'RFP'
    return default
def ptext(p): return ''.join(t.text or '' for t in p.iter(q('t')))
def strip_prefix(p,n):
    for t in p.iter(q('t')):
        if n<=0: break
        s=t.text or ''
        if len(s)<=n: n-=len(s); t.text=''
        else: t.text=s[n:]; t.set('{http://www.w3.org/XML/1998/namespace}space','preserve'); n=0
    for r in list(p.findall(q('r'))):
        if not ''.join(t.text or '' for t in r.findall(q('t'))) and not [c for c in r if c.tag not in (q('rPr'),q('t'))]:
            p.remove(r)
def set_style(p,sid):
    ppr=p.find(q('pPr'))
    if ppr is None:
        ppr=etree.Element(q('pPr')); p.insert(0,ppr)
    for tag in ('pStyle','numPr','ind','jc','spacing','keepNext'):
        for e in ppr.findall(q(tag)): ppr.remove(e)
    ps=etree.Element(q('pStyle')); ps.set(q('val'),sid); ppr.insert(0,ps)
def main(src,dst):
    zin=zipfile.ZipFile(src); root=etree.fromstring(zin.read('word/document.xml'))
    styles=zin.read('word/styles.xml').decode('utf-8','ignore')
    have={s for s in ('RFP','Rog','RFA') if 'w:styleId="%s"'%s in styles}
    if not have: sys.exit('This document has no RFP, Rog, or RFA style. Convert on a Written Discovery template first.')
    body=root.find(q('body')); counts={}; heads=0
    labels=[LABEL.match(ptext(p)) for p in body.findall(q('p'))]
    kinds=[style_for(m.group(1),None) for m in labels if m]
    default=next((k for k in kinds if k),'RFP')
    for p in body.findall(q('p')):
        tx=ptext(p); m=LABEL.match(tx)
        ppr=p.find(q('pPr')); sid=None
        if ppr is not None and ppr.find(q('pStyle')) is not None: sid=ppr.find(q('pStyle')).get(q('val'))
        if m:
            st=style_for(m.group(1),default)
            if st not in have: sys.exit('Style %s is missing from this document.'%st)
            strip_prefix(p,m.end()); set_style(p,st)
            for r in p.findall(q('r')):
                rp=r.find(q('rPr'))
                if rp is not None:
                    for b in rp.findall(q('b'))+rp.findall(q('bCs')): rp.remove(b)
            counts[st]=counts.get(st,0)+1
        elif sid=='Heading2' and tx.strip():
            set_style(p,'Title'); heads+=1
    xrefs=sorted(set(XREF.findall(''.join(ptext(p)+'\n' for p in body.iter(q('p'))))))
    zout=zipfile.ZipFile(dst+'.tmp','w',zipfile.ZIP_DEFLATED)
    for it in zin.infolist():
        d=zin.read(it.filename)
        if it.filename=='word/document.xml': d=etree.tostring(root,xml_declaration=True,encoding='UTF-8',standalone=True)
        zout.writestr(it,d)
    zout.close(); zin.close(); shutil.move(dst+'.tmp',dst)
    print('Styled:',', '.join('%s x%d'%(k,v) for k,v in counts.items()) or 'nothing','| headings to Title:',heads)
    if xrefs: print('Typed cross-references to check by hand:', '; '.join(xrefs))
if __name__=='__main__':
    if len(sys.argv)<2: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2] if len(sys.argv)>2 else sys.argv[1])
