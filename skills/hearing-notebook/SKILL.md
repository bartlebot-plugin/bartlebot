---
name: hearing-notebook
description: Prepare a Hearing Notebook — a complete, print-ready binder of all documents and authorities the arguing attorney will need at the hearing. Identifies the hearing details and pending motions, assembles document and authorities indexes, compiles PDFs with tabbed slipsheets, and generates cover page and spine inserts. Use when preparing for any court hearing, oral argument, or similar proceeding.
argument-hint: '<case name, hearing date or motion(s) being heard — e.g. "Doe v. Acme, oral argument on class certification appeal" or "Smith v. Widget, motion to dismiss hearing 4/15/26">'
---

# Hearing Notebook Command

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

Prepare a complete Hearing Notebook for the arguing attorney. The notebook is a print-ready binder (or set of binders) containing every document and authority needed at the hearing.

> **Work sequentially; finalize each step before the next, and assemble only once.** Every PAUSE and availability gate below is a hard stop. Do not assemble any notebook PDF until all of its inputs are final and verified: all opinions/documents present (no placeholders), all statutory text present, all summaries QC'd, and all opinions highlighted. Assembling from incomplete inputs forces repeated rebuilds — gather and verify everything first, then assemble in one pass.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

---

## Before You Begin

1. Load the **pdf** skill — you will need it for PDF assembly.
2. Load the **docx** skill — you will need it for cover pages and spines.
3. Read `_system/protocols.md` and the case's `00-master-summary.md` to orient yourself.
4. Load `04-legal-issues.md`, `06-deadlines-and-tasks.md`, and `07-procedural-history.md` for hearing context.
5. Read the model documents — the firm's copy in `_system/templates/` when one exists, otherwise the plugin's generic `references/templates/` version (conventions §15, template lookup):
   - `INDEX - Hearing Notebook.docx` — model index format
   - `COVER - Hearing Notebook.docx` — model cover page format (the shipped model uses a California-style two-column pleading caption; conform the caption to the forum's format, e.g., a federal or Texas-style caption, when the case is elsewhere)
   - `SPINE - Hearing Notebook.docx` — model spine format
6. **Output folder.** Create `[Case]/work-product/hearing-notebooks/YYYY-MM-DD_[Hearing-Slug]/` (the hearing date; e.g. `2026-11-19_PA-Hearing`). Everything this command produces goes there: indexes, assembled volume PDFs, covers, spines, highlighted opinions (in a `highlighted-opinions/` subfolder), and any working files. The only exception is the QC'd case summaries, which go to `legal-research/case-summaries/` (Step 7). Never create a folder at the case folder's top level.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, the notebook, its inserts, and new case summaries are new files and are written as usual by anyone. Any change to the case files (`00`–`08`) or filing of a document goes through the team-mode skill's "Before Any Write" check and is queued if the user is not the acting manager. Solo mode: no change.

---

## PART A — DOCUMENT NOTEBOOK

### Step 1: Identify Hearing Details

Determine the following from the case files, calendar, and docket:

- **Date and time** of the hearing
- **Location** (courtroom, department, floor, remote link if applicable)
- **Hearing officer** (judge, magistrate, arbitrator, or appellate panel)
- **Motion(s) set for decision** — identify every motion on the hearing calendar

**PAUSE.** Present this information to the user in a clear summary. Wait for the user to confirm or correct before proceeding.

### Step 2: Build the Document Index

Create a tabbed index of every key docket entry relevant to the hearing. The index must include:

- **All briefing on the motion(s) being heard** — moving papers, oppositions, replies, sur-replies, and every exhibit attached to or filed with each brief
- **Any document the Court will need to consult** to decide the motion — for example:
  - The operative Complaint for a motion to dismiss
  - The Answer for a summary judgment motion
  - Relevant discovery responses, deposition excerpts, or declarations
  - Prior court orders bearing on the issues
  - Scheduling orders or stipulations

**Format the index as a table** following the model `INDEX - Hearing Notebook.docx` (firm copy first):

| TAB NO. | TITLE | FILING DATE |
|---------|-------|-------------|
| 1 | [Document title] | [Date] |
| 2 | [Document title] | [Date] |

**Volume management:** If the notebook will exceed 500 double-sided pages (approximately 1,000 printed pages front-and-back), break the index into separate volumes of no more than 500 double-sided pages each. Use volume headers in the index table (e.g., "VOLUME 1 — Briefs and Exhibits") following the model format.

**PAUSE.** Present the proposed document index to the user. Wait for the user to review, add, remove, or reorder documents before proceeding.

### Step 3: Confirm Document Availability

After the index is approved, verify that you have copies of every listed document in the case files. Search the case folder's `docket/`, `discovery/`, `depositions/`, and `key-documents/` subfolders.

- **If any documents are missing**, present a list to the user and ask them to provide copies.
- **Do not proceed to assembly until all documents are accounted for.**

### Step 4: Assemble Document PDF(s)

Assemble a single print-ready PDF for each volume of the notebook. Follow these rules:

1. **Tab slipsheets:** Before each document, insert a slipsheet page displaying the Tab Number centered on the page in large, bold font (minimum 72pt). The slipsheet serves as the tab divider.
2. **Odd-page starts:** Every document must begin on an odd-numbered (front-facing) page. After each tab slipsheet, check whether the next page is odd or even. If the document would start on an even-numbered (back-facing) page, insert a blank page before the document.
3. **Document order:** Follow the approved index exactly.
4. **Page size:** Letter (8.5 × 11 inches), portrait orientation.

Save each assembled volume PDF in the output folder (Before You Begin, item 6):
- `YYYY-MM-DD_Hearing_Notebook_Vol1.pdf`
- `YYYY-MM-DD_Hearing_Notebook_Vol2.pdf` (if multiple volumes)

**Present the PDF(s) to the user for download and printing.**

### Step 5: Create Cover Page and Spine Inserts

Using the model documents (firm copies in `_system/templates/` first) as templates, create:

1. **Cover page** (`COVER - [Case Short Name] [Hearing Type].docx`):
   - Case number
   - Court name (full formal name)
   - Party names and designations
   - Judge or panel
   - Trial court information (if appellate)
   - Notebook title (e.g., "MOTION TO DISMISS HEARING DOCUMENTS" or "ORAL ARGUMENT DOCUMENTS")
   - Volume number if multiple volumes (e.g., "VOLUME 1 OF 3")
   - Contents summary (what categories of documents are in this volume)
   - Attorney name and contact information (use firm information from the case file or CLAUDE.md)

2. **Spine insert** (`SPINE - [Case Short Name] [Hearing Type].docx`):
   - Short case name (e.g., "DOE V. ACME HEALTH")
   - Hearing type (e.g., "MOTION TO DISMISS HEARING" or "ORAL ARGUMENT")
   - Hearing date
   - Volume number (e.g., "VOL. 1 OF 3")
   - The spine text is duplicated on the page so it can be cut and inserted from either direction.

**Present the cover and spine documents to the user for download and printing.**

---

## PART B — AUTHORITIES NOTEBOOK

### Step 6: Build the Authorities Index

Review all briefing on the motion(s) being heard and create an index of key cases and authorities cited in the briefing:

- **Include:**
  - Cases relied on for substantive legal points
  - Key statutes and regulations cited in the briefing
  - Administrative rulings, legislative history, or secondary sources that figure prominently in the arguments

- **Exclude:**
  - Cases cited only for non-controversial procedural points (e.g., standard of review boilerplate where the standard is undisputed)
  - Minor cases that merely reinforce a point discussed at greater length through a key authority
  - Passing "see also" or "cf." citations that add nothing beyond the primary authorities

**Format the authorities index as a table**, organized alphabetically, with the Tab column on the left (the same position as in the document index):

| TAB NO. | AUTHORITY |
|---------|-----------|
| 1 | *ABM Industries Overtime Cases*, 19 Cal.App.5th 277 (2017) |
| 2 | Cal. Civ. Code § 56.05 |

Follow the model index format in `INDEX - Hearing Notebook.docx` (firm copy first), which uses separate sections for cases, statutes, and other categories of authorities as appropriate. Where the model's authorities table shows the Tab column on the right, move it to the left when building the index.

**Volume management:** If the authorities notebook will exceed 500 double-sided pages, break into separate volumes of no more than 500 double-sided pages each.

**PAUSE.** Present the proposed authorities index to the user. Wait for the user to review, add, remove, or reorder authorities before proceeding.

### Step 7: Confirm, QC, and Prepare All Authorities

Complete every sub-step below before any assembly. This is the step that most often gets short-circuited; do not begin Step 8 until the readiness gate in 7e passes.

**7a — Availability.** Verify you have the materials for every listed authority in the case folder's `legal-research/` subfolders (and `legal-research/case-summaries/`). Authorities are frequently shared across the firm's related cases — also search sibling case folders' `legal-research/` libraries before treating anything as missing.

- For each case: a PDF of the opinion and a case summary (`[CaseName]_Case_Summary.md`).
- For each statute, regulation, or constitutional provision: the full text.

**If any case opinions are missing**, present a Westlaw retrieval list (volume, reporter, starting page only — no party names or parentheticals):

```
123 F.Supp.2d 345; 456 F.3d 789; 78 Cal.App.4th 901
```

**If any statutes or regulations are missing**, list the sections to pull. Request all missing items (opinions and statutory text) in a single batch and wait for them before proceeding.

**7b — Verify each opinion matches its index entry.** For every authority, confirm the PDF on hand is the exact decision the index cites — correct court, year, and reporter. Watch for multiple decisions in the same litigation (a district court opinion versus the court of appeals opinion; successive rulings at different Westlaw cites). If the moving and opposing briefs rely on different decisions in the same case, include each cited decision. Correct the index citation if the verified opinion differs from what was listed.

**7c — QC and retarget every case summary.** Summaries pulled from the firm's shared library were written for a different case and must be made specific to this matter before they go in the binder:

- Rewrite the **"Cited by"** section to state where the authority appears in *this* case's briefing — which brief (moving, opposition, reply) and the page or pin cite — and the proposition it is cited for. Note when both sides cite it.
- Rewrite the **"Relevance"** section to address *this* hearing and the specific claims and issues at stake.
- **Audit for accuracy:** confirm the summary actually describes the cited case (a file named for one case may summarize a different, similarly-named case); verify the header citation (reporter, court, year) against the brief's table of authorities; and confirm the Facts and Holding are for the correct decision. Fix any errors.
- For any case lacking a summary, create one from the primary source using the **opinion-summary** skill — grounded in the opinion, never inferred.

Save the QC'd, case-specific summaries in *this* matter's `legal-research/case-summaries/`.

**7d — Highlight every opinion, following the opinion-summary skill's "PDF Highlighting" standard.** Highlighting is a required input, not an optional add-on — and it must follow the firm standard, not an improvised keyword search. Load the **opinion-summary** skill and apply its "PDF Highlighting" section to each opinion:

- Highlight **passages, not stray words.** Never highlight a common term (e.g., "contents," "injury," "release") at every occurrence — that defeats the purpose. Select the tightest passage that captures each point.
- Use the five color-coded categories from the skill: **yellow** for the specific language the briefing quotes or paraphrases (cross-reference the briefs to find exactly which sentences are cited); **green** for procedural posture / standard of review; **blue** for the key comparable or distinguishable facts (cross-reference the case's `00-master-summary.md`); **orange** for the holdings; **pink** for the court's rulings and disposition on the relevant issues.
- Observe the skill's **restraint rule**: if more than roughly 20% of an opinion is highlighted, reassess.
- After highlighting, open and spot-check each PDF to confirm the highlights landed on the intended passages; for any passage `search_for()` misses, use a shorter distinctive fragment (see the skill's search-failure guidance).

**7e — Readiness gate (hard stop).** Do not proceed to Step 8 until ALL of the following are true:

- [ ] Every opinion and every statute is present (no placeholders).
- [ ] Every opinion verified to match its index entry (7b).
- [ ] Every summary QC'd and retargeted to this case (7c).
- [ ] Every opinion highlighted and verified (7d).

If any box is unchecked, pause and resolve it first. Assemble in a single pass once the gate passes.

### Step 8: Assemble Authorities PDF(s)

Assemble once, only after the Step 7e readiness gate passes. Assemble a single print-ready PDF for each volume of the authorities notebook. Follow these rules:

**Case-name italics:** When rendering case names on tab slipsheets and at the top of each summary, italicize only the case name (the *party v. party* portion) — not the reporter, court, or year. Follow the governing citation manual's convention (e.g., Bluebook: *Smith v. Facebook, Inc.*, 262 F. Supp. 3d 943 (N.D. Cal. 2017); California Style Manual: *Smith v. Facebook, Inc.* (N.D. Cal. 2017) 262 F.Supp.3d 943).

1. **Tab slipsheets:** Before each authority, insert a slipsheet page displaying the Tab Number centered on the page in large, bold font (minimum 72pt).
2. **Case authorities — include both:**
   - The **case summary** (printed first, immediately after the tab slipsheet)
   - The **highlighted PDF** of the opinion (printed immediately after the summary)
3. **Statutes and regulations:** Include the full text of each cited statutory or regulatory provision.
4. **Odd-page starts:** Every new tab (authority) must begin on an odd-numbered (front-facing) page. Insert blank slipsheets as needed.
5. **Authority order:** Follow the approved authorities index exactly.
6. **Page size:** Letter (8.5 × 11 inches), portrait orientation.

Save each assembled volume PDF in the output folder:
- `YYYY-MM-DD_Authorities_Notebook_Vol1.pdf`

**Present the PDF(s) to the user for download and printing.**

### Step 9: Create Authorities Cover Page and Spine Inserts

Using the same model documents, create cover page and spine insert documents for the authorities notebook:

1. **Cover page** — Same format as the document notebook cover, but with:
   - Notebook title reflecting contents (e.g., "KEY CASES AND STATUTES" or "ORAL ARGUMENT AUTHORITIES")
   - Contents summary listing categories included (e.g., "Key Cases / Statutes / Appellate Justice Cases")

2. **Spine insert** — Same format, with the authorities notebook title and volume number.

**Present the cover and spine documents to the user for download and printing.**

---

## Delivery Summary

After completing all steps, present the user with a final checklist:

- [ ] Document Notebook: index approved, PDF(s) assembled, cover and spine created
- [ ] Authorities Notebook: index approved, PDF(s) assembled, cover and spine created
- [ ] All documents accounted for (no missing items)
- [ ] Volume count: [X] document volume(s) + [Y] authorities volume(s)

Note any outstanding items (missing documents, cases needing summaries, unhighlighted PDFs) and recommended next steps.
