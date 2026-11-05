---
name: table-of-authorities
description: Mark citations in a Word brief with TA fields and insert an automated Table of Authorities that regenerates as the brief changes. MANDATORY TRIGGERS — table of authorities, TOA, mark authorities, mark citations for the table, regenerate the table of authorities, update the TOA, insert a table of authorities, TA fields. Use whenever a brief needs a table of authorities, when new authorities have been added to an already-marked brief, or when the user asks to mark citations in a .docx. Works directly on the filed .docx — never rebuilds from markdown.
---

# Table of Authorities

Mark every legal citation in a brief with a Word TA field and insert TOA fields so Word regenerates the table on demand (F9). The value of marking over hand-building the table: when the brief is edited later, only new authorities need marking and the table rebuilds itself with correct page numbers.

Work directly on the .docx with python-docx using the helpers in `scripts/toa_helpers.py`. The docx-canonical rule applies: never regenerate a marked brief from markdown — the TA marks live only in the .docx.

## Firm defaults

- **Categories (simplified set)**: 1 = Cases; 2 = Statutes & Rules (statutes, constitutional provisions, regulations, and court rules all in category 2); 3 = Other Authorities (treatises, articles, everything else). Record citations do not go in the table and are never marked.
- **Passim**: on — the TOA fields carry `\p`, so an authority cited on more than five pages shows "passim."
- **Formatting**: entry formatting is preserved (no `\f` switch) — italicize case names inside the TA field's long-citation text so they come out italic in the table. Statute and rule cites are roman.
- **Styles**: "Table of Authorities" and "TOA Heading" paragraph styles are set to line spacing **Exactly 18 pt, space after 6 pt, left-aligned (never justified), Times New Roman** (`ensure_toa_styles` does this — 9/3/2026). Never format table paragraphs directly — direct formatting is lost on every F9 update; the styles are what survive. Post-generation check: the `Table of Authorities` style's `w:jc` is `left` and no entry is stretched to the right margin by justification.
- **Line break after case name**: every case (category 1) long cite embeds a line break in the `\l` text after the comma following the case name — pass a `("\n", False)` part, e.g. `[("Herian v. Se. Bank, N.A.", True), (",", False), ("\n", False), ("564 So. 2d 213 (Fla. 4th DCA 1990)", False)]`. The generated entry then wraps after the case name and, because the break lives inside the TA field, it survives every F9 (a manual Shift+Enter in the table would not). Statutes and rules get no break.
- **Headings**: manual "Cases" / "Statutes & Rules" / "Other Authorities" heading paragraphs styled "TOA Heading", each followed by its own `{ TOA \c N \p }` field. No `\h` switch (Word's auto-headings would use its default category names, not ours).

## Workflow

### 1. Inventory and assign short forms

Read the brief and list every legal citation — long cites, subsequent short cites, and every *Id.* that refers to a marked authority. For each authority assign:

- **Category** (1, 2, or 3 per the defaults above)
- **Short form** — the internal `\s` key, unique per authority. Use the party-name short cite actually used in the brief (e.g. "Escobedo", "Sanchez"), or the section number for statutes ("§ 56.10"). Matching the brief's real short cites makes later re-marking passes trivial.
- **Long-citation text** — the full cite **without any pinpoint page** (pinpoints never appear in a TOA). Note which spans are italic.

Present the inventory as a table (authority, category, short form, number of references) and get the user's approval before marking. If a `bartlebot:cite-check` has been run on this brief, start from its authority inventory rather than re-deriving one.

### 2. Mark the citations

Stage the .docx, copy it out of uploads, and mark it with `toa_helpers`:

```python
import sys; sys.path.insert(0, "<skill-path>/scripts")
from docx import Document
import toa_helpers as H

doc = Document("brief.docx")
H.ensure_toa_styles(doc)

# After the last run of a long citation:
H.insert_runs_after(last_run, H.ta_field_runs(
    [("Escobedo v. Illinois", True), (", 378 U.S. 478 (1964)", False)],
    short="Escobedo", category=1))

# After each subsequent short cite or Id. referring to that authority:
H.insert_runs_after(short_cite_run, H.ta_short_field_runs("Escobedo", 1))
```

Marking rules:

- Insert the TA field **immediately after the citation it marks**, inside the same paragraph. Citations often span multiple runs — find the run containing the end of the cite; split the run first if the cite ends mid-run.
- Mark the long cite once with `ta_field_runs`; mark **every** subsequent reference — short cites and *Id.* cites — with `ta_short_field_runs`, so the table's page list (or passim call) is complete.
- **Never put `w:vanish` (hidden text) on any TA field run.** Word's own Mark Citation writes TA fields without it, and hidden formatting on the field runs makes Word's TOA scan skip every entry ("No table of authorities entries found"). A TA field has no result, so it displays nothing anyway unless field codes are shown; `toa_helpers` emits the correct form.
- No straight double quotes inside the long-citation text (they delimit the field argument); use typographic quotes if a title contains quotation marks.
- **Mark citations in footnotes too.** TA fields go in the footnote paragraph immediately after the cite, the same as in body text. python-docx exposes the footnotes part only as a generic part: parse `part.blob` with lxml, insert the field runs, and write the result back to `part._blob`. Include footnote cites in the Step 1 inventory so none is missed.
- **Do not mark citations in headings.** An authority cited only in a heading stays unmarked and out of the TOA; tell the user which authorities this affects in the Step 4 hand-off so counsel can decide whether to add a cite in text.

See `references/field-reference.md` for the raw field syntax and edge cases (footnote citations, string cites, authorities cited only once).

### 3. Insert the TOA block

Place the table where the brief's TOA page belongs (typically after the Table of Contents). `H.insert_toa_block(doc)` appends headings + fields at the document end; to place them elsewhere, build the paragraphs with `toa_field_paragraph` and move them, or insert at the existing TOA placeholder. Include only categories actually used in the brief.

If the brief already contains TOA fields from a prior pass, do not insert a second block — new marks feed the existing fields.

### 4. Verify and hand off

- Round-trip the file (reopen with python-docx) and confirm: styles present with exact 18 pt / 6 pt after; one TA field per reference; category numbers match the approved inventory; no pinpoints in any `\l` text.
- **Confirm no duplicate `w:styleId` values in styles.xml** (`re.findall(r'w:styleId="([^"]+)"', styles_xml)` — every id once). Duplicate style ids make Word treat the file as damaged and TOA generation fails with "no entries found." The helpers guard against this, but verify anyway.
- **Confirm rPr child order is schema-valid** and **confirm no `w:vanish` appears in any TA field run** — Word is stricter than python-docx or LibreOffice, and either defect makes Word ignore the marks.
- Deliver the marked .docx and commit it per the normal delivery flow.
- Tell the user: **page numbers populate only in Word** — press **Ctrl+A, then F9** (updating each TOA section) after any edit, and make cosmetic tweaks to the table only via the two styles, since direct formatting is wiped on update. New citations added later are marked in Word with **Alt+Shift+I** (assign the same category and short form conventions) — or by running this skill again, which marks only the unmarked cites.

## Re-marking after edits

When the user returns with an edited brief: inventory only citations without an adjacent TA field, present the delta table for approval, mark them with the same short-form conventions, and remind the user to F9. Never re-mark already-marked citations (duplicate TA fields produce duplicate entries).
