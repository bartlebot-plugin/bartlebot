---
name: trial-prep
description: Prepare for trial in two phases. PHASE 1 (early trial prep) creates a comprehensive todo list of trial preparation tasks — exhibit list, witness list, motions in limine with proposed orders, pretrial motions, trial briefs, and jury charge. PHASE 2 (1-2 weeks before trial) assembles a print-ready Trial Notebook and a separate Deposition Notebook. Use when a trial date has been set or is approaching.
argument-hint: '<case name and trial date — e.g. "Doe v. Acme, trial 6/15/26" or "Smith v. Widget, trial prep phase 2">'
---

# Trial Preparation Command

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

Prepare for trial. This command operates in two phases depending on how close the trial date is.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

---

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before adding tasks or updating case files. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Notebooks and indexes are new files and are written as usual. Solo mode: no change.

## Before You Begin

1. Read `_system/protocols.md` and the case's `00-master-summary.md`.
2. Load `01-claims-and-elements.md`, `02-chronology.md`, `03-witness-summaries.md`, `04-legal-issues.md`, `06-deadlines-and-tasks.md`, and `07-procedural-history.md`.
3. Check `work-product/` for a proof outline (`*_Proof-Outline.md`). If there is one, use it to build the witness list, the exhibit list, and the jury charge tasks. If there is none, offer to build one with the **proof-outline** skill before the task list.
4. Identify the trial date and determine which phase applies:
   - **Phase 1** — Trial is more than two weeks away, or the user asks for early trial prep or a task list.
   - **Phase 2** — Trial is within two weeks, or the user asks for trial notebooks or assembly.
   - If the user does not specify, ask which phase they need.
5. **Output folder (Phase 2).** Create `[Case]/work-product/trial-notebooks/YYYY-MM-DD_Trial/` (the trial date). Every Phase 2 output goes there: indexes, assembled PDFs, covers, and spines. Never create a folder at the case folder's top level.

---

## PHASE 1: EARLY TRIAL PREPARATION

Generate a comprehensive trial preparation task list. After confirmation, the tasks are created in the case's task list (protocols Section 12) with due dates working backward from the trial date; only the trial-date-derived **deadlines** (pretrial filing deadlines, the trial date itself) go in `06-deadlines-and-tasks.md`.

### Step 1: Identify Trial Parameters

Determine and confirm:
- **Trial date and estimated duration**
- **Court and department**
- **Judge** (and any known preferences or tentative rulings)
- **Jury or bench trial**
- **Pretrial conference date** (if set)
- **Pretrial filing deadlines** (motions in limine, exhibit lists, witness lists, jury instructions — check local rules and any scheduling order)

**PAUSE.** Present this information to the user and wait for confirmation or corrections.

### Step 2: Build the Trial Preparation Task List

Create tasks in the following categories. For each task, include a target date based on filing deadlines and working backward from trial.

#### A. Exhibit List

- [ ] Compile a master exhibit list of all documents to be offered into evidence
- [ ] Organize exhibits by topic, chronology, or witness (confirm preferred organization with user)
- [ ] For each exhibit, confirm: (1) it is in the case files, (2) it has been produced in discovery or is otherwise admissible, (3) identify any anticipated objections
- [ ] Create the exhibit list in the format required by local rules (typically: exhibit number, description, date, Bates range if applicable)
- [ ] Prepare exhibit binders or electronic exhibit packages

#### B. Witness List

- [ ] Compile a list of all potential trial witnesses (fact and expert)
- [ ] For each witness, identify: (1) what testimony they will provide, (2) which claims/elements their testimony supports, (3) estimated time for direct examination, (4) whether they require a subpoena
- [ ] Cross-reference against `03-witness-summaries.md` and deposition transcripts
- [ ] Determine witness order and prepare a proposed trial schedule

#### C. Motions in Limine

- [ ] Review `04-legal-issues.md` and identify every evidentiary issue likely to arise at trial
- [ ] For each evidentiary issue, determine whether a motion in limine is appropriate
- [ ] Draft motions in limine on each identified issue (use the **motion-brief** skill for each)
- [ ] Draft proposed orders for each motion in limine
- [ ] Review opposing party's expected motions in limine and prepare responses (use the **response-brief** skill)

**For each motion in limine, the task list should identify:**
- The evidentiary issue
- Which party's evidence is at stake
- The applicable evidentiary rule(s)
- Whether we are moving to exclude or to admit
- Target filing date

#### D. Pretrial Motions

- [ ] Identify any pretrial motions that should be filed (e.g., motion for directed verdict on specific claims, motion to bifurcate, Daubert/Kelly motions on expert testimony)
- [ ] For each pretrial motion, create a drafting task with the appropriate brief skill
- [ ] Identify any pretrial motions the opposing party is likely to file and prepare responses

#### E. Trial Briefs

- [ ] Review `04-legal-issues.md` and identify every contested legal issue expected to arise during trial
- [ ] For each issue, determine whether a trial brief is needed
- [ ] Create a drafting task for each trial brief (use the **motion-brief** skill)

**Common trial brief topics:**
- Standard of proof and burden allocation
- Measure of damages and damages methodology
- Admissibility of specific categories of evidence
- Applicable legal standards for each claim
- Class action trial management (if applicable)

#### F. Jury Charge

- [ ] Review the `jury-charge/` subfolder for any existing draft instructions
- [ ] Identify the elements of each claim and defense that require jury instructions
- [ ] Draft proposed jury instructions for each claim, defense, and damages theory
- [ ] Research pattern jury instructions for the jurisdiction (CACI for California, Fifth Circuit Pattern for federal courts in the Fifth Circuit, etc.)
- [ ] Draft proposed verdict form(s)
- [ ] Draft proposed special interrogatories (if applicable)
- [ ] Anticipate opponent's proposed instructions and prepare objections

### Step 3: Present and Confirm Task List

**PAUSE.** Present the complete task list to the user, organized by category with target dates. Ask:

1. Are there additional tasks to add?
2. Should any tasks be removed or deprioritized?
3. Are the target dates realistic?
4. Who is responsible for each task?

After the user approves, create the tasks in the case's task list under a parent task "Trial Preparation" (one subtask per item, grouped by the categories above, P2 by default), following the confirmation workflow in protocols Section 12. Add the pretrial filing deadlines and trial date to `06-deadlines-and-tasks.md` with their sources, and log the update.

---

## PHASE 2: TRIAL NOTEBOOK AND DEPOSITION NOTEBOOK ASSEMBLY

Assemble print-ready binders for trial. This phase assumes that the documents listed below have already been created (via Phase 1 tasks or otherwise). If any are missing, flag them and ask the user whether to proceed without them or wait.

### Before Assembly

1. Load the **pdf** skill — you will need it for PDF assembly.
2. Load the **docx** skill — you will need it for cover pages and spines.
3. Read the model documents — the firm's copy in `_system/templates/` when one exists, otherwise the plugin's generic `references/templates/` version (conventions §15, template lookup) — (the same models the hearing-notebook command uses):
   - `INDEX - Hearing Notebook.docx` — model index format
   - `COVER - Hearing Notebook.docx` — model cover page format
   - `SPINE - Hearing Notebook.docx` — model spine format

---

### PART A — TRIAL NOTEBOOK

#### Step 4: Confirm Trial Notebook Contents

Verify that you have copies of every document needed for the trial notebook. The trial notebook must include all of the following sections:

| Section | Contents | Source Location |
|---------|----------|----------------|
| **Exhibit List** | Master exhibit list with columns for: Exhibit No., Description, Offered (checkbox), Admitted (checkbox), Objection, Ruling | Case working directory or `court-procedures/` |
| **Motions in Limine** | All motions in limine filed by both sides, with proposed and entered orders | `docket/` |
| **Pretrial Motions & Rulings** | All pretrial motions filed by both sides, with rulings | `docket/` |
| **Trial Briefs** | All trial briefs filed by both sides | `docket/` |
| **Live Complaint** | The operative complaint (most recently filed version) | `docket/` |
| **Answer** | The operative answer (most recently filed version) | `docket/` |
| **Discovery Responses — Ours** | All discovery responses served by our side (interrogatory answers, RFP responses, RFA responses) | `discovery/responses/` |
| **Discovery Responses — Theirs** | All discovery responses served by the opposing party | `discovery/responses/` |
| **Jury Charges — Ours** | Our proposed jury instructions and verdict form | `jury-charge/` |
| **Jury Charges — Theirs** | Opposing party's proposed jury instructions and verdict form | `jury-charge/` |

**If any documents are missing**, present a list to the user and ask them to provide copies. Do not proceed to assembly until all documents are accounted for or the user confirms to proceed without them.

**PAUSE.** Present the proposed trial notebook contents to the user. Wait for confirmation or changes.

#### Step 5: Build the Trial Notebook Index

Create a tabbed index following the model format:

| TAB NO. | TITLE | DATE |
|---------|-------|------|
| **SECTION 1 — EXHIBIT LIST** | | |
| 1 | Master Exhibit List | [date] |
| **SECTION 2 — MOTIONS IN LIMINE** | | |
| 2 | Plaintiffs' Motion in Limine No. 1 — [topic] | [date] |
| 3 | [Proposed] Order on Plaintiffs' MIL No. 1 | [date] |
| 4 | Defendant's Opposition to Plaintiffs' MIL No. 1 | [date] |
| ... | ... | ... |
| **SECTION 3 — PRETRIAL MOTIONS & RULINGS** | | |
| ... | ... | ... |

Continue through all sections. Use section headers in the index table for each major section.

**Volume management:** If the notebook exceeds 500 double-sided pages, break into separate volumes. The exhibit list should always be in Volume 1 for quick reference.

**PAUSE.** Present the index to the user for review and approval.

#### Step 6: Assemble Trial Notebook PDF(s)

Follow the same assembly rules as the hearing-notebook command:

1. **Tab slipsheets:** Before each document, insert a slipsheet displaying the Tab Number in large, bold font (minimum 72pt).
2. **Section dividers:** Before each major section, insert a slipsheet displaying the Section name in large, bold font.
3. **Odd-page starts:** Every document begins on an odd-numbered (front-facing) page. Insert blank pages as needed.
4. **Exhibit list format:** The exhibit list should include tracking columns (Offered, Admitted, Objection, Ruling) with enough space for handwritten notes during trial.
5. **Document order:** Follow the approved index.

Save assembled PDFs in the output folder (Before You Begin, item 5):
- `YYYY-MM-DD_Trial_Notebook_Vol1.pdf`
- `YYYY-MM-DD_Trial_Notebook_Vol2.pdf` (if needed)

**Present the PDF(s) to the user for download and printing.**

#### Step 7: Create Trial Notebook Cover and Spine

Using the model documents, create:

1. **Cover page** — Case caption, court, judge, "TRIAL NOTEBOOK," volume number if multiple, contents summary, attorney contact information.
2. **Spine insert** — Short case name, "TRIAL," trial date, volume number.

**Present to the user for download and printing.**

---

### PART B — DEPOSITION NOTEBOOK

#### Step 8: Inventory All Depositions

Search the case's `depositions/` subfolder and compile a complete list of every deposition taken by both sides:

| # | Deponent | Date | Taken By | Transcript Pages | Condensed Available? |
|---|----------|------|----------|-----------------|---------------------|
| 1 | John Smith | 3/15/25 | Plaintiffs | 245 pp. | Yes / No |
| 2 | Jane Doe | 4/2/25 | Defendants | 180 pp. | Yes / No |

Also search for:
- **Deposition testimony designations** — lists of designated testimony each party intends to use at trial
- **Deposition objections** — each party's objections to the other side's designations

**If any transcripts or designations are missing**, ask the user to provide them.

**PAUSE.** Present the deposition inventory and wait for confirmation.

#### Step 9: Build the Deposition Notebook Index

Create a tabbed index organized by deponent (alphabetical or chronological — confirm preference with user):

| TAB NO. | TITLE | DATE |
|---------|-------|------|
| **DEPOSITION TRANSCRIPTS** | | |
| 1 | Jane Doe — Condensed Transcript | 4/2/25 |
| 2 | John Smith — Condensed Transcript | 3/15/25 |
| ... | ... | ... |
| **TESTIMONY DESIGNATIONS & OBJECTIONS** | | |
| [X] | Plaintiffs' Deposition Testimony Designations | [date] |
| [X+1] | Defendants' Objections to Plaintiffs' Designations | [date] |
| [X+2] | Defendants' Deposition Testimony Designations | [date] |
| [X+3] | Plaintiffs' Objections to Defendants' Designations | [date] |

**Volume management:** Deposition notebooks are often large. Break into volumes of no more than 500 double-sided pages. Consider organizing volumes by deponent groups if the case has many depositions.

**PAUSE.** Present the index to the user for review and approval.

#### Step 10: Assemble Deposition Notebook PDF(s)

Follow the standard assembly rules:

1. **Tab slipsheets** before each deponent's transcript and before the designations section.
2. **Condensed transcripts preferred** — use condensed (4-pages-per-sheet) transcripts if available. If only full transcripts are available, note this to the user and use the full versions.
3. **Odd-page starts** for each new tab.
4. **Designations and objections** — include all designation and objection documents from both sides after the transcripts.

Save assembled PDFs in the output folder (Before You Begin, item 5):
- `YYYY-MM-DD_Deposition_Notebook_Vol1.pdf`
- `YYYY-MM-DD_Deposition_Notebook_Vol2.pdf` (if needed)

**Present the PDF(s) to the user for download and printing.**

#### Step 11: Create Deposition Notebook Cover and Spine

Using the model documents, create:

1. **Cover page** — Case caption, court, judge, "DEPOSITION TRANSCRIPTS," volume number, contents summary (list of deponents in this volume), attorney contact information.
2. **Spine insert** — Short case name, "DEPOSITIONS," trial date, volume number.

**Present to the user for download and printing.**

---

## Delivery Summary

After completing all applicable steps, present a final checklist:

**Phase 1 (if completed):**
- [ ] Trial preparation tasks created in the case's task list (or, with no task app, listed for the user); pretrial deadlines added to `06-deadlines-and-tasks.md`
- [ ] [X] total tasks across [Y] categories
- [ ] Next upcoming deadline: [date — task]

**Phase 2 (if completed):**
- [ ] Trial Notebook: index approved, [X] volume(s) assembled, cover and spine created
- [ ] Deposition Notebook: index approved, [X] volume(s) assembled, cover and spine created
- [ ] All documents accounted for (or missing items noted)
- [ ] Total binder count: [X] trial volume(s) + [Y] deposition volume(s)

Note any outstanding items and recommended next steps.
