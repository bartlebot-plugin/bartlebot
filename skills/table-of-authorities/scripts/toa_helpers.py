"""Helpers for marking Table of Authorities citations (TA fields) and
inserting TOA fields in a .docx via python-docx.

TA fields are written WITHOUT w:vanish, exactly as Word 365's Mark Citation
writes them — hidden formatting on the field runs makes Word report "No
table of authorities entries found." A TA field has no result, so it
displays nothing unless field codes are shown.

Import these from generated code; do not run this file directly.

Conventions (firm defaults):
- Categories: 1 = Cases, 2 = Statutes & Rules, 3 = Other Authorities
- Passim on (\\p switch on the TOA field)
- Entry formatting preserved (no \\f switch), so italics in the long
  citation text carry into the generated table
- Manual category headings (TOA fields have no \\h switch); headings are
  styled "TOA Heading"
- "Table of Authorities" and "TOA Heading" paragraph styles: line spacing
  Exactly 18 pt, space after 6 pt, LEFT-aligned (never justified), Times
  New Roman (9/3/2026)
"""

from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx.shared import Pt

CATEGORIES = {1: "Cases", 2: "Statutes & Rules", 3: "Other Authorities"}


# ---------------------------------------------------------------- styles

def ensure_toa_styles(doc):
    """Create or normalize the two TOA paragraph styles.

    Table of Authorities: line spacing Exactly 18 pt, space after 6 pt,
    hanging indent 0.25", right-aligned tab with dot leader at the right
    margin is left to Word's insert (the TOA field supplies its own tab).
    TOA Heading: bold, same spacing.
    """
    styles = doc.styles

    def _get_or_add(name, style_id):
        # CRITICAL: check by styleId AND case-insensitive name before adding.
        # Most documents carry latent built-in styles named in lowercase
        # ("table of authorities"); python-docx's name lookup misses them and
        # add_style() then creates a DUPLICATE styleId — invalid OOXML that
        # makes Word treat the file as damaged (TOA generation fails with
        # "no entries found"). Never let that happen.
        for s in styles.element.findall(qn("w:style")):
            if s.get(qn("w:styleId")) == style_id:
                from docx.styles.style import BaseStyle, _ParagraphStyle
                return _ParagraphStyle(s)
            nm = s.find(qn("w:name"))
            if nm is not None and (nm.get(qn("w:val")) or "").lower() == name.lower():
                from docx.styles.style import _ParagraphStyle
                return _ParagraphStyle(s)
        return styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)

    toa = _get_or_add("Table of Authorities", "TableofAuthorities")
    pf = toa.paragraph_format
    _set_exact_line_spacing(toa, 18)
    pf.space_after = Pt(6)
    pf.space_before = Pt(0)
    pf.left_indent = Pt(18)          # 0.25"
    pf.first_line_indent = Pt(-18)   # hanging
    pf.alignment = WD_ALIGN_PARAGRAPH.LEFT   # firm rule: never justified
    _set_font_tnr(toa)

    head = _get_or_add("TOA Heading", "TOAHeading")
    hpf = head.paragraph_format
    _set_exact_line_spacing(head, 18)
    hpf.space_after = Pt(6)
    hpf.alignment = WD_ALIGN_PARAGRAPH.LEFT
    head.font.bold = True
    _set_font_tnr(head)
    return toa, head


def _set_font_tnr(style):
    """Times New Roman on every rFonts slot of the style (trial-court
    pleadings are Times New Roman throughout; purges Equity faces)."""
    rPr = style.element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), "Times New Roman")
    for attr in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
        if qn(attr) in rFonts.attrib:
            del rFonts.attrib[qn(attr)]


def _set_exact_line_spacing(style, points):
    """python-docx has no 'exactly' rule setter that survives round-trips
    reliably across styles; set the XML directly."""
    pPr = style.element.get_or_add_pPr()
    spacing = pPr.find(qn("w:spacing"))
    if spacing is None:
        spacing = OxmlElement("w:spacing")
        # schema order: w:spacing must precede w:ind/w:jc — insert, don't append
        ind = pPr.find(qn("w:ind"))
        jc = pPr.find(qn("w:jc"))
        anchor = ind if ind is not None else jc
        if anchor is not None:
            anchor.addprevious(spacing)
        else:
            pPr.append(spacing)
    spacing.set(qn("w:line"), str(int(points * 20)))  # twentieths of a point
    spacing.set(qn("w:lineRule"), "exact")


# ------------------------------------------------------------- TA fields

def _fld_char(char_type):
    fc = OxmlElement("w:fldChar")
    fc.set(qn("w:fldCharType"), char_type)
    return fc


def _instr_text(text, italic=False):
    # NO w:vanish: Word's own Mark Citation writes TA fields WITHOUT hidden
    # formatting (a TA field displays nothing anyway — it has no result), and
    # w:vanish on the field runs makes Word's TOA scan skip the entries
    # entirely ("No table of authorities entries found").
    r = OxmlElement("w:r")
    if italic:
        rPr = OxmlElement("w:rPr")
        rPr.append(OxmlElement("w:i"))
        rPr.append(OxmlElement("w:iCs"))
        r.append(rPr)
    t = OxmlElement("w:instrText")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    r.append(t)
    return r


def ta_field_runs(long_parts, short, category):
    """Build the w:r elements of a { TA ... } field (never hidden text — see _instr_text).

    long_parts: list of (text, italic) tuples for the \\l long-citation
        text — split so case names can be italic while the reporter cite
        is roman, e.g. [("Escobedo v. Illinois", True),
        (", 378 U.S. 478 (1964)", False)].
        Omit pinpoint page cites — they do not belong in the table.
        Double quotes inside the text must be avoided or replaced with
        typographic quotes; straight quotes delimit the switch argument.
    short: internal short-cite key, e.g. "Escobedo". Must be unique per
        authority and is matched when marking later short cites.
    category: 1 Cases, 2 Statutes & Rules, 3 Other Authorities.

    Returns a list of w:r elements to append inside a paragraph,
    immediately after the citation's last run.
    """
    runs = []
    begin = OxmlElement("w:r")
    begin.append(_fld_char("begin"))
    runs.append(begin)

    runs.append(_instr_text(' TA \\l "'))
    for text, italic in long_parts:
        if text == "\n":
            # Embedded line break inside the \l argument: the generated TOA
            # entry breaks here, and unlike a manual Shift+Enter added to the
            # table, it SURVIVES every F9 regeneration. Firm convention: one
            # break after the comma following the case name (cases only).
            br = OxmlElement("w:r")
            br.append(OxmlElement("w:br"))
            runs.append(br)
        else:
            runs.append(_instr_text(text, italic=italic))
    runs.append(_instr_text(f'" \\s "{short}" \\c {int(category)} '))

    end = OxmlElement("w:r")
    end.append(_fld_char("end"))
    runs.append(end)
    return runs


def ta_short_field_runs(short, category):
    """{ TA \\s "short" \\c N } field marking a subsequent short
    cite or Id. cite of an already-marked authority."""
    runs = []
    begin = OxmlElement("w:r")
    begin.append(_fld_char("begin"))
    runs.append(begin)
    runs.append(_instr_text(f' TA \\s "{short}" \\c {int(category)} '))
    end = OxmlElement("w:r")
    end.append(_fld_char("end"))
    runs.append(end)
    return runs


def insert_runs_after(run, new_runs):
    """Insert w:r elements immediately after an existing python-docx Run."""
    anchor = run._r
    for r in new_runs:
        anchor.addnext(r)
        anchor = r


def append_runs(paragraph, new_runs):
    for r in new_runs:
        paragraph._p.append(r)


# ------------------------------------------------------------ TOA fields

def _styled_paragraph(doc, text, style_id):
    """Add a paragraph and set its style BY STYLE ID at the XML level.
    python-docx's name lookup misses latent built-in styles whose stored
    name is lowercase ('toa heading'), so never assign these by name."""
    p = doc.add_paragraph(text)
    pPr = p._p.get_or_add_pPr()
    ps = OxmlElement("w:pStyle")
    ps.set(qn("w:val"), style_id)
    pPr.insert(0, ps)
    return p


def toa_field_paragraph(doc, category, passim=True):
    """Append a paragraph containing { TOA \\c N \\p }, styled
    'Table of Authorities'. No \\h — headings are separate paragraphs."""
    p = _styled_paragraph(doc, "", "TableofAuthorities")
    begin = OxmlElement("w:r")
    begin.append(_fld_char("begin"))
    p._p.append(begin)
    instr = OxmlElement("w:r")
    t = OxmlElement("w:instrText")
    t.set(qn("xml:space"), "preserve")
    t.text = f' TOA \\c "{int(category)}"' + (" \\p " if passim else " ")
    instr.append(t)
    p._p.append(instr)
    sep = OxmlElement("w:r")
    sep.append(_fld_char("separate"))
    p._p.append(sep)
    placeholder = OxmlElement("w:r")
    pt = OxmlElement("w:t")
    pt.text = "Right-click and choose Update Field (or Ctrl+A, F9) to build this table."
    placeholder.append(pt)
    p._p.append(placeholder)
    end = OxmlElement("w:r")
    end.append(_fld_char("end"))
    p._p.append(end)
    return p


def insert_toa_block(doc, categories=(1, 2, 3), passim=True):
    """Append a full TOA block: for each category, a 'TOA Heading'
    paragraph with the category name, then its TOA field paragraph."""
    ensure_toa_styles(doc)
    for c in categories:
        _styled_paragraph(doc, CATEGORIES.get(c, f"Category {c}"), "TOAHeading")
        toa_field_paragraph(doc, c, passim=passim)
    return doc
