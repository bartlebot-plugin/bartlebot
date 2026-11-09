---
name: word-templates
description: Create and use per-case Word shell documents (pre-formatted caption, attorney block, signature block, and paragraph styles) when drafting any court filing as a .docx. MANDATORY TRIGGERS — shell document, document shell, caption shell, declaration shell, create a shell, use the shell, case template, pleading template, new declaration, draft a declaration, and any task that creates a Word document to be filed with a court in a specific case. Check for a case shell BEFORE building a court-filed .docx from scratch or from markdown conversion.
---

# Word Templates and Case Shells

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

A shell is a Word document that already contains everything constant about a case's filings — attorney block, court name, caption with parties and case number, judge and department, signature block or jurat, and the firm's paragraph styles — with placeholders for everything that varies. Drafting into a shell eliminates caption errors (wrong case number, wrong judge, wrong party name) and formatting rework.

## Read First

Before filling or creating any shell, read `{plugin}/skills/convert-to-word/references/word-document-conventions.md` (firm footer, signature-block, list-style, small-caps, and shell-audit rules) and, if present, `_system/word-conventions-pending.md`.

## Where Shells Live

Each case has a `templates/` folder at the case root (e.g., `Smith-v-Acme/templates/`). Shells are named `<CaseNickname>-<Type>-Shell.docx`:

- `<Case>-Declaration-Shell.docx` — declaration with jurat ("I declare under penalty of perjury...")
- `<Case>-Pleading-Shell.docx` — motion/brief/notice with counsel signature block
- `<Case>-Proposed-Order-Shell.docx` — caption with judge signature line

Not every case needs every type; create them as needed.

## Base Templates (when no filed document exists)

The firm's base templates live in `_system/templates/` (its own, or the copies `/bartlebot:setup` filled from the plugin's generic `references/templates/`); use the plugin's version only when the firm has none (conventions §15, template lookup). Use them to create a case's first shell when nothing has been filed yet, and as the formatting reference when auditing an existing shell.

Court (two sets: a California line-numbered set, prefixed `CA`, and an unlined set for every other court):

- **`CA Pleading.dotx`** — California superior court motion/brief shell: 1-28 line numbers, body text at exactly 24 pt line spacing, caption with County placeholder, full motion block (Date, Time, Dept., Judge, Action Filed, Trial Date), CLASS ACTION designation, counsel block with State Bar numbers. Four sections already in place: caption, notice of motion (roman i, ii, …), TOC/TOA (roman, continuing), memorandum (arabic from 1) — see §16 of the conventions.
- **`CA Declaration.dotx`** — California declaration shell with the Section 2015.5 jurat ("under the laws of the State of California").
- **`CA Proposed Order.dotx`** — California proposed order shell; judge line reads "Judge of the Superior Court," and the first page begins on line 8, leaving the first eight lines clear for the clerk's file stamp.
- **`Pleading.dotx`** — non-line-numbered pleading shell for federal courts and state courts outside California (federal-style caption, rebuilt to the state court's format when needed with District/Division placeholders); body text also exactly 24 pt; numbered from page 1, sections added by `md2docx.py` only when a document has preliminary matter or a cover page. Heading 2 per conventions §23 (18 pt exact, 6 pt before and after).
- **`Declaration.dotx`** — non-line-numbered declaration for courts outside California, built from `Pleading.dotx` (same caption, bindings, and footers): "Declaration of " + the bound `Title` control (the declarant's name, `--title`), the standing "I, [declarant], am counsel…" paragraph, `{BODY}` for the numbered paragraphs, the federal jurat (28 U.S.C. § 1746, "under the laws of the United States of America"), and the `Dated:` / `/s/` signature line. No counsel block or certificate of service.
- **`Proposed Order.dotx`** — non-California proposed order built from `Pleading.dotx` (same caption, bindings, and footers): "[Proposed] " + the bound `Title` control, the standing "Having considered…" paragraph, `{BODY}` for the findings, "It is therefore ORDERED that {…}.", the §23 signature line (single-spaced, 24 pt before; Dated blank at 2", judge's blank at 6.4"), then "Hon. {Name}" / "United States District Judge" at 3.75" (change the judge's title for a state court). No attorney signature block or certificate of service.

Discovery (federal forms; caption placeholders `{Insert}`/`{State}` on the plain, unlined versions, which also serve other courts with the caption and rule references rebuilt; California federal line-numbered pleading paper on the `- CAND` / `- CACD` variants):

- **`Written Discovery.dotx`** (+ `- CAND`, `- CACD`) — requests for production / interrogatories / requests for admission: Definitions and Instructions, `{BODY}` for the requests under the repeated title, counsel signature block, certificate of service.
- **`Depo Notice.dotx`** (+ `- CAND`, `- CACD`) — Rule 30 deposition notice with a subpoena duces tecum section (`{BODY}` = the documents list).
- **`30(b)(6) Notice.dotx`** (+ `- CAND`, `- CACD`) — Rule 30(b)(6) notice (`{BODY}` = the topics).
- **`Initial Disclosures.dotx`** (+ `- CAND`) — Rule 26(a)(1) disclosures, four fixed sections; the plain version is unlined with the `{Insert}`/`{State}` caption and the unlined counsel block, signature, and certificate of service from `Written Discovery.dotx`.

Correspondence and internal: **`Letterhead.dotx`** (one `<Initials> Letterhead.dotx` per attorney in `_system/templates/`), **`Fax.dotx`**, **`Memorandum.dotx`** (see conventions Part B and §15). Filing: **`FilingChecklist.dotx`**. Engagement: **`POA and Contingent Fee Agreement.dotx`** (class), **`Individual Contingent Fee Agreement.dotx`**, **`Hourly Fee Agreement.dotx`** (see the fee-agreement skill).

**Selection rule (two sets — 11/4/2026):** Some courts require line-numbered pleading paper. The plugin ships a line-numbered set for California courts, which require it, and an unlined set for every other court. California state court → the `CA` templates. California federal court → the `- CAND` variants for every district except the Central District, changing the court name in the caption (Eastern, Southern, or Northern District); the Central District → the `- CACD` variants, which use 14 pt type (C.D. Cal. L.R. 11-3.1.1). Any other court → `Pleading.dotx`, `Declaration.dotx`, `Proposed Order.dotx`, or the plain discovery templates, with the caption rebuilt to that court's format. Never file a California state- or federal-court document without line numbers. If another court requires line numbers or a special format (check the case's `court-procedures/` folder and the forum's rules), use the firm's own template in `_system/templates/` if it has one; otherwise start from the unlined set, tell the user the plugin has no template for that format, and conform the document to the rule.

**Formatting standards baked into every template (do not undo when filling):**

- Times New Roman throughout — body, every heading level, heading and outline numbers, footers. No Equity face anywhere in the package (styles, numbering, theme, embedded fonts). Conventions §2.
- Body text (`Body Text` style): line spacing exactly 24 pt.
- Heading 1: line spacing exactly 24 pt, 0 pt before, 0 pt after. Heading 2: exactly 18 pt, 0 before, 12 pt after. Headings 3-5: exactly 18 pt, 0 before, 6 pt after. Block Text exactly 18 pt / 6 pt after; ABC List exactly 18 pt / 6 pt after, 0.8" left / 0.75" right / 0.3" hanging; Claim for Relief exactly 15 pt, 1" left and right; footnote separator 0 pt after. Conventions §22.
- `Table of Authorities` / `TOA Heading` styles left-aligned. Conventions §17.
- Signature lines are paragraphs at exactly 15 pt whose line is one underlined tab to a fixed stop — never underscores. "Respectfully submitted," sits at 3.25"; `Dated: … By: /s/ Name` lines carry explicit stops at 3.25" ("By:") and 3.5" (the `/s/` signature); every signature-block line and "Attorneys for …" is indented 3.5" to align with the `/s/`. Conventions §22. Conventions §§4, 18.
- Pagination per conventions §16: every page with text is numbered; preliminary matter roman, memorandum arabic from 1, a caption-only cover unnumbered. Each pleading template carries a first-page footer without a PAGE field (`footer6.xml` in `CA Pleading`, `footer2.xml` in `Pleading`) that `md2docx.py --cover-page` activates with `titlePg`.
- A `{BODY}` paragraph marks where a converted markdown body goes (conventions §15); keep it when stripping a filed document into a shell.
- Case number and document title are content controls tagged `Case No.` and `Title`, data-bound to the core `Subject` and `Title` document properties (caption and every footer). Fill them by setting the properties — `doc.core_properties.subject` (lead case number) and `doc.core_properties.title` (the variable title fragment: declarant name, relief requested, or motion title) — never by editing the control text; Word overwrites control text from the property on open, and an empty property blanks the field. Every other variable (hearing date/time, department, judge, action-filed and trial dates, attorney, signing/filing date) is a plain `{Bracketed}` placeholder filled by run-aware text replacement. Consolidated cases: lead number in the control, second number as plain text beside it.
- Audit footers on every shell derived from these or older templates: no leftover case numbers or titles from prior matters, no stray document-ID strings, page numbering restarts where the sections require.

**Counsel and signature blocks:** the base templates carry only the firm's own block. When creating a case shell, add signature and counsel blocks for ALL co-counsel appearing in that case (e.g., every firm on a joint-prosecution team), sourced from a filed document in the case docket.

## Creating a Shell

1. **Source the caption from a filed document.** Pull the caption block, attorney block, case number, judge, and department from a recent filing in the case's `docket/` folder — a primary source, not memory or the case-analysis files. If an editable .docx of a recent filing exists in `drafts/`, start from that; strip the body, keep the frame — and keep the section structure (caption / notice / TOC-TOA / memorandum) and its page-number formats when the filing has one; put a `{BODY}` paragraph where the body was.
2. **Verify against the docket**: correct court and county; exact party names as pled; singular vs. plural "Defendant(s)"; case number character-for-character; current judge and courtroom or department (judges get reassigned — check the most recent minute order).
3. **Replace variable content with visible placeholders** in curly braces: `{DOCUMENT TITLE}`, `{DECLARANT}`, `{SIGNING DATE}`, `{HEARING DATE}`, `{BODY}`. Placeholders must be impossible to mistake for final text. Set `Subject` to the lead case number on the shell itself so every copy inherits it; leave `Title` as the placeholder fragment.
4. **Confirm the shell with the user before saving** — show the caption and placeholders.
5. Save to `<case>/templates/` and note the shell in the case's `00-master-summary.md` file inventory if one is maintained.

## Using a Shell

1. **Always check `<case>/templates/` before creating any court-filed .docx.** If a suitable shell exists, copy it to the destination (never edit the shell in place) and fill it in. If none exists, offer to create one as part of the task.
2. **Fill via python-docx**. Set `core_properties.subject` and `core_properties.title` first. Then replace placeholder runs while preserving the shell's styles. Do not rebuild paragraphs wholesale — replace text within runs so formatting survives.
3. For documents drafted in markdown, use the shell as the `--reference` for `md2docx.py`: because every shell carries a `{BODY}` paragraph, the script keeps the caption, signature block, and footers and drops the body in at the placeholder; pass `--case-no`/`--title` for the bound controls and `--fill "{Placeholder}=value"` for everything else (convert-to-word SKILL, "Frames"). Transplanting a separately converted body by hand is the fallback for a shell that predates `{BODY}` — add the placeholder to the shell while you are there.
4. **After filling, verify**: no unresolved `{...}` placeholders remain; party names and case number match the shell; the document title is correct; confirm both properties are populated, every `Case No.`/`Title` control carries a `w:dataBinding` (`ns0:subject` / `ns0:title`), no control is bound to any other property, and no `{...}`/`[...]` placeholder remains in document, header, or footer parts. Then the v4.0.0 format audit: `grep Equity` over the package returns nothing; no run of three or more underscores in any signature block, and every signature line is an underlined tab at exact 15 pt; TOA style left-aligned; page numbers in the exported PDF follow conventions §16.
5. **Once the filled `.docx` exists, apply the docx-canonical rule** (convert-to-word skill, Step 5): archive the `.md`, edit only the `.docx`, never rebuild from markdown without instruction.

## Maintaining Shells

- When anything constant changes — judge reassignment, added/dismissed parties, counsel changes, new case number after consolidation — update the shell first, then flag any pending drafts built from the old shell.
- Shells are case-specific. Firm-wide templates (memo, letterheads, fax, filing checklist) live in `_system/templates/`, with the plugin's generic versions as the fallback; anything with a case caption belongs in that case's `templates/` folder.
- The `bartlebot:open-case` command creates the `templates/` folder at case setup; the first shell is typically created when the first court filing is drafted.
