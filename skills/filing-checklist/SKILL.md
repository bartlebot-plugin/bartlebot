---
name: filing-checklist
description: Set up and maintain a filing checklist system for complex multi-document filings. Creates a dedicated filing folder with a serial-numbered checklist index, numbered working drafts that sort in checklist order, and a Filing subfolder for finalized PDFs. MANDATORY TRIGGERS — complex filing, filing checklist, filing package, assemble the filing, filing folder, preliminary approval filing, motion package, compile the filing, filing index, what still needs to be done for the filing, filing status. Use whenever the firm is preparing a filing composed of multiple documents (motion plus declarations, exhibits, and proposed orders) or when the user asks about the status of such a filing.
---

# Filing Checklist System

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

A system for tracking and assembling complex filings — any filing composed of multiple documents (motion, memorandum, declarations, exhibits, proposed orders). The checklist is the index; the folder mirrors the index; the Filing subfolder holds what is ready to file.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before updating case files or the calendar. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. The filing folder and its drafts follow the drafting rule: a new file is fine; before editing a checklist or draft another person is working on, ask and take the Dropbox (or SharePoint) lock. Solo mode: no change.

## Core Design

1. **One folder per filing**, inside the case's `drafts/` folder, named `YYYY-MM_<Filing-Name>` (e.g., `2026-07_PA-Filing`), dated by when preparation began.
2. **The checklist is document 00** — `00_Filing-Checklist.docx` — so it sorts first. It contains a three-column table: **No. | Title | Status**. Every document that will be filed gets its own serial number, including declaration exhibits that will be filed as attachments. Serial numbers are typed manually, never auto-numbered: they are identifiers baked into filenames and cross-references ("Assembled into No. 16"), and Word auto-numbering silently renumbers every later row when a row is inserted mid-table.
3. **Working drafts carry their serial number** as a two-digit filename prefix (`01_`, `02_`, ...) followed by a short hyphenated description (e.g., `08_Johnson-Declaration.docx`). The folder therefore sorts in the same order as the checklist. Gaps in the folder (numbers with no file yet) are expected — they show what is still missing.
4. **The `Filing/` subfolder holds finalized documents in PDF**, with the same serial prefix and name. A document moves to `Filing/` only when it is truly ready to file (signed if a declaration; assembled with its exhibits; caption verified). When a document moves to `Filing/`, update its checklist status.
5. **Markdown drafts and the docx-canonical rule**: Claude drafts in markdown and gives the user the `.md` for feedback first. Convert to `.docx` once, after feedback (or when the user asks for Word directly), with the same serial prefix, then apply the docx-canonical rule (convert-to-word skill, Step 5): the `.md` moves to the filing folder's `_archive/` subfolder, every later edit is made in the `.docx`, and the `.docx` is never rebuilt from markdown without the user's instruction. Note "docx-canonical" in the checklist status.
6. **Settlement agreement drafts live in `settlement/`, not the filing folder.** Settlement agreement drafts and redlines exchanged during negotiation live in the case's `settlement/` folder, named `YYYY-MM-DD_Settlement-Agreement_<Author-and-Stage>.docx` (e.g., `_GRSM-Redline`, `_Class-Counsel-Response-Redline`). The filing folder's settlement-agreement item holds only the current operative version, replaced as each round closes and finally by the executed agreement.

7. **`_superseded/` subfolder** inside the filing folder holds superseded drafts, defective executions, and wrong-signer versions, moved out of the root and `Filing/` so they never get filed by mistake. Rename each to say why it was superseded.
8. **Unredacted executed originals never live in the filing folder.** E-sign envelopes with audit trails, unredacted signature pages, and executed declarations that reveal a pseudonymous plaintiff's true name (signature script, audit trail, or metadata) go elsewhere: unredacted signature pages destined for the final executed agreement in `settlement/executed-originals_DO-NOT-FILE/` (nothing else goes there), and e-sign envelopes, audit trails, and as-received executed declarations in `settlement/e-signature-records_DO-NOT-FILE/` (equivalent folders beside the filing folder in a non-settlement matter). The filing folder holds only drafts and file-ready versions, redacted where a true name would otherwise appear. Signature pages sent to opposing counsel are the unredacted originals; only the court-filed version is redacted.

## Paragraph Styles in the Checklist

The checklist template (`FilingChecklist.dotx`) defines a linked multilevel style system that encodes the filing structure and status. **The skill must apply these styles to every row** — never leave whatever style a copied row happened to carry. In the **Title column**, assign each document's paragraph style by its position in the filing hierarchy (style names as Word displays them, with the style IDs used by python-docx in parentheses):

- **`Filing`** (`Filing`): each document e-filed on its own — the notice of motion and motion/memorandum, each separately filed declaration, each proposed order, the proof of service. Renders with a plain bullet.
- **`Level 1 Exhibit`** (`Level1Exhibit`): an exhibit attached to a Filing (a declaration filed as an exhibit to the motion; an exhibit to a declaration that is itself a Filing). Renders "> Ex. 1, 2, ...".
- **`Level 2 Exhibit`** (`Level2Exhibit`): an exhibit to a Level 1 Exhibit (e.g., the settlement agreement attached to a counsel declaration that is itself an exhibit to the motion; a CV attached to an expert declaration). Renders ">> Ex. A, B, ...".
- **`Level 3 Exhibit`** (`Level3Exhibit`): an exhibit to a Level 2 Exhibit (e.g., class notices and claim form attached to the settlement agreement). Renders ">>> Ex. 1, 2, ...".

Numbering restarts under each parent, so the rendered numbers follow the firm convention: Exhibit 1; Exhibit A to Exhibit 1; Exhibit 1 to Exhibit A to Exhibit 1. Never type exhibit numbers or letters into the title text; the styles supply them.

The level a row carries is not decoration: it is what tells the assembly step (below) which documents are filed alone and which are compiled into a parent PDF with slipsheets and bookmarks. A row whose title does not show its level cannot be assembled correctly.

**Copied and moved rows.** When a row is added by copying an existing row, reset both the Title style and the Status style explicitly. When the filing structure changes (e.g., declarations moved from exhibits-to-the-motion to separately filed documents after the court-requirements check, or the reverse), restyle every affected row and re-verify every cross-reference that cited an old number or letter.

**The style-generated numbers are the source of truth for exhibit numbers and letters.** Use them when inserting and cite-checking record citations and when labeling exhibit slipsheets during assembly. If a document moves in the hierarchy, restyle it and re-verify every cross-reference that cited its old number or letter.

**Lettered variant.** When a Level 1 document arrives already drafted by someone else with numbered exhibits (e.g., a settlement agreement with Exhibits 1–5), the user may switch Level 1 to letters (Ex. A, B, C) by editing the multilevel list style in that filing's checklist. Treat a lettered checklist as deliberate; never restyle it back to the default.

**Status column.** Style every status paragraph `Undone` (empty checkbox bullet) while any work remains. Switch it to `DONE` (checked checkbox) once the document's final PDF is in the `Filing/` subfolder.

## Setting Up a New Filing

0. **Check the court's filing requirements before anything else.** The filing structure — and therefore the checklist hierarchy and how the PDFs are assembled — depends on the court. Before building the checklist, read the local rules, the judge's standing orders, and the e-filing guide in the case's `court-procedures/` folder (retrieve them if missing) and determine: whether declarations are filed as exhibits to the main brief or as separate documents; whether each document and each exhibit is uploaded as its own PDF or each document is compiled with its exhibits into one PDF; whether exhibits need an index, slipsheets, and bookmarks; and any page or size limits per upload. Typical patterns — verify for the specific court: **federal courts** generally take declarations as exhibits to the main brief (`Level 1 Exhibit`), with each document and each exhibit uploaded as a separate PDF; **California state courts** generally do not make declarations exhibits to the brief (each declaration is its own `Filing`) and require each document that has exhibits to be compiled as a single PDF with its exhibits, bookmarked and with an index of exhibits. Record the answer at the top of the checklist (a one-line note under the title, e.g., "CA Superior Court — separate declarations; each document compiled with exhibits, bookmarked, with exhibit index") so every later session assembles the same way.
1. **Inventory first.** Identify every document the filing requires. For a motion, work from: the motion/memorandum itself; the notice of motion; every supporting declaration (counsel, class representatives, defendant's representative, administrator, experts); every exhibit to each declaration; the agreement or instrument being approved and its exhibits; and every proposed order or judgment. Check court-specific requirements (e.g., `legal-research/judge-*-settlement-rulings/` folders or `court-procedures/`) for documents the assigned judge expects.
2. **Confirm the list and numbering with the user before creating anything.** Present the proposed checklist (numbers, titles, current status) and the proposed folder name. Renumber so every document has its own serial number; do not use letter suffixes unless the user prefers them.
3. **Create the folder and subfolder** (`drafts/YYYY-MM_<Filing-Name>/` and `Filing/`).
4. **Create `00_Filing-Checklist.docx`.** Start from `_system/templates/FilingChecklist.dotx`; if it is missing, copy it from the plugin's `references/templates/FilingChecklist.dotx`. Assign each Title-column paragraph its hierarchy style and each Status-column paragraph `Undone` per "Paragraph Styles in the Checklist" above; the hierarchy follows the court-requirements answer from step 0. Type the serial number into the No. column as plain text (Normal style); never leave auto-numbering in that column.
5. **File existing drafts** into the folder with their serial prefixes. Copy, do not move, documents that also live elsewhere in the case file.

## Status Vocabulary

Keep statuses short and factual. Common values, in rough lifecycle order:

- `Draft needed`
- `Needed from <source>` (co-counsel, defense counsel, expert, administrator)
- `Draft in folder (M/D)` / `Draft circulated`
- `Current version in folder (M/D)`
- `Awaiting <event>` (defense comments, lodestar info, signature)
- `Signed M/D; in Filing folder`
- `Assembled into No. NN` (for exhibits merged into a parent document)

Statuses may combine: `Signed 7/9; caption corrections needed before filing`.

## Maintaining the Checklist

- Update the status column every time a document in the folder changes state. The checklist must always answer "what still needs to be done" without opening any other document.
- When new versions of documents arrive, replace the working copy in the folder (same serial number and name) and update the status. Never leave two versions of the same serial number in the main folder.
- When asked for filing status, read the checklist and report: what is ready, what is in progress, and what is outstanding with who owes it.

## Consistency Checks (run on every document added to the folder)

- **Party names and number**: verify the correct defendant name(s) and singular/plural usage ("Defendant" vs. "Defendants") match the operative complaint and settlement papers. Fix editable drafts; flag signed documents for re-execution.
- **Case number, court, judge, department**: verify against the docket, and check the case number everywhere it appears per `_system/protocols.md` §15 item 2. A wrong case number or judge name in a signed declaration must be flagged for correction before filing.
- **Cross-references**: exhibit letters/numbers cited in a declaration must match the exhibits actually attached; Bates numbers cited must match the produced documents.
- **Placeholders**: scan for unresolved placeholders (`{...}`, `{verify}`, blanks) and list them in the status column or report.
- **Shell document properties** (pre-PDF): for any document built on a case shell or court template, confirm the core `Subject` (lead case number) and `Title` (title fragment) properties are populated — the `Case No.` and `Title` content controls render from them on open — and, in the exported PDF, read the footer case number and title on page 1 and on page 2+ (first-page and continuation footers are separate parts).
- **Pagination and format** (in the exported PDF, per `word-document-conventions.md` §§16–18): a caption-only cover page carries no page number; a notice of motion and any TOC/TOA are numbered i, ii, … in one continuous roman sequence; the Memorandum of Points and Authorities restarts at 1; every other document is numbered from page 1. Times New Roman throughout including heading numbers; Table of Authorities left-aligned; signature lines are underlined tabs at exact 15 pt, never underscores.

## Finalization and Assembly

- **Ask before changing anything during final assembly.** Once final assembly begins, do not edit any document on your own initiative — including error corrections found during review. Deliver findings and paste-ready corrections in chat, and edit only on the user's explicit go-ahead.
- **Every exhibit gets a slipsheet.** Each exhibit filed as an attachment — at every level of the hierarchy — is preceded by a slipsheet bearing its exhibit number or letter (EXHIBIT 1; EXHIBIT A; ...). Slipsheet labels must match the checklist's style-assigned exhibit numbers and letters.
- Declarations with exhibits: assemble the signed declaration with its slipsheeted exhibits into a single PDF in `Filing/`, named for the declaration's serial number. Keep the loose source files in the main folder with their own serial numbers and mark them `Assembled into No. NN`.
- Scanned signed documents: OCR them (add a text layer) before placing in `Filing/`.
- Native-format exhibits (spreadsheets, code exports): generate a paginated PDF rendering for filing, identified by Bates number where applicable; keep the native file alongside.
- Email correspondence (.msg/.eml) rendered to PDF for exhibits is rendered compactly: single-spaced at ~11 pt with runs of blank lines collapsed, a header block (From / Sent / To / Cc / Subject) followed by the verbatim body. Preserve full content — quoted threads and disclaimers included; compress presentation only.
- **Build complete filing packages from the checklist hierarchy, per the court-requirements note (step 0).** Walk the checklist: every `Filing` row becomes one PDF in `Filing/`; every exhibit row is compiled into its parent's PDF, in order, each behind its slipsheet, with the parent's own exhibits nested at their level — unless the court takes each exhibit as a separate upload, in which case each exhibit becomes its own slipsheeted PDF named `NN_Ex-<label>_<description>.pdf` under the parent's serial number. Every compiled PDF carries a bookmark for the parent document and one for each exhibit (label and short title), and, where the court requires it, an index of exhibits immediately after the parent document. Confirm the compiled page count equals the sum of its parts.
- Before reporting the filing ready, verify: every checklist row is `DONE` or accounted for; `Filing/` contains exactly one PDF per serial number; no document contains unresolved placeholders; and the Pre-Filing Final Checks in `_system/protocols.md` §15 have been run.

## Exhibit assembly and the Filing folder

**Exhibit index and bookmarks.** Follow the forum's exhibit rules (Step 0). Where a court has no rule, an index and bookmarks are still good practice. E.g., in California state court, any filing with exhibits must include an index of exhibits that briefly describes each exhibit and identifies its number or letter and page number. (Cal. Rules of Court, rule 3.1110(f)(1) — a statewide requirement, not a local rule.) Electronic exhibits must carry electronic bookmarks linking to the first page of each exhibit, with titles identifying the exhibit number or letter and briefly describing it. (Rule 3.1110(f)(4); verify any additional bookmarking requirements in the local e-filing order, e.g., the LASC Presiding Judge's First Amended General Order re Electronic Filing.)

**Filing folder hygiene.** The filing folder's `Filing/` subfolder holds exactly the documents to be e-filed — no more, no less. Include the Word version of any proposed order if the court requires one. Build components (assembled exhibit compilations, clean sub-documents that file only inside another document's exhibits, pre-compilation versions) go to a `components/` subfolder so nothing extraneous can be e-filed by mistake. The canonical executed agreement, if any, is also preserved in the case's `settlement/` folder.

## Integration

- Use **bartlebot:convert-to-word** to convert drafted markdown to Word, and **bartlebot:word-templates** for the case caption/signature shell when creating new Word documents. Read `skills/convert-to-word/references/word-document-conventions.md` before any Word formatting work.
- Use **bartlebot:cite-check** and **bartlebot:proofread** on briefs before they move to `Filing/`.
- Use the checklist's style-assigned exhibit numbers and letters as the source of truth for record citations when drafting and when running **bartlebot:cite-check**.
- Deadlines associated with the filing belong in `06-deadlines-and-tasks.md` and the calendar per `_system/protocols.md`.
