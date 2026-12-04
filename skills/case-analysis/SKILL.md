---
name: case-analysis
description: Generate and maintain comprehensive case analysis files for litigation matters. Creates and updates a structured set of Markdown files within the BartleBot folder — including master summary, claims and elements, chronology, witness summaries, legal issues, discovery status, deadlines, and procedural history. Use when starting a new case, receiving new documents, updating case files, or when any task requires loading case context.
---

# Case Analysis Skill

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before creating or updating any case file. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Reading and context-loading are unaffected. Solo mode: no change.

## Overview

This skill enables Claude to generate and maintain a comprehensive, file-based case analysis system for litigation matters. Rather than a single monolithic document, the case analysis is distributed across a set of specialized Markdown files stored in a persistent folder structure under the BartleBot folder. This system supports efficient context-loading for different task types and grows with the case as new documents and developments arrive.

## File System Integration

### Location
All case files live under the user's selected folder at:
```
<BartleBot folder>/[Case-Short-Name]/
```

### System Files
Protocols, templates, and the case index live at:
```
<BartleBot folder>/_system/
```

### Before Any Case-Related Task
1. Read `_system/protocols.md` to refresh context-loading rules.
2. Identify the relevant case folder.
3. ALWAYS read `[Case]/00-master-summary.md`.
4. Load additional specialized files per the context-loading protocol for the task type (see protocols.md Section 3).
5. Check `[Case]/06-deadlines-and-tasks.md` and flag anything due within 14 days.
6. **Look before asking.** Before asking the user a case fact (what a hearing was about, who filed a motion, when something was served), check the case files, then the firm's document system (`dms` in firm settings), then the user's email. Ask only what those sources do not answer, and say where you looked.

## When to Use This Skill

- **New case intake**: Create a new case folder and populate initial files from complaint and other founding documents
- **Document intake**: When the user provides a new document — classify, store, and update relevant summary files
- **Case updates**: Incorporate new facts, rulings, or developments into the appropriate files
- **Cross-reference**: Load case context before drafting briefs, discovery, deposition outlines, or other work product
- **Strategy sessions**: Review themes, weaknesses, and open questions across files
- **Trial preparation**: Ensure all elements have evidentiary support mapped across files
- **Deadline check**: Review and update deadlines and open questions

## Core Principles

### 1. Element-Driven Organization
Every claim rises or falls on its elements. The claims-and-elements file (01) organizes around legal elements, mapping facts and evidence to each element systematically. Gaps become visible. Strengths become clear.

### 2. Living File System
The case files are not one-time products. They grow with the case. New documents, deposition testimony, and legal developments are incorporated as they arrive. Every modified file gets a date-stamped update log entry (the master summary's entries go in `09-update-log.md`, not in the summary).

### 3. Compact Master Summary, Detailed Specialized Files
The master summary (00) is kept to about 1,200 words (~150 short lines) — just enough to orient any task. Detailed analysis lives in the specialized files (01–07) and is loaded selectively based on the task.

### 4. Posture Awareness
Take the firm's posture from the master summary: plaintiff or defendant, individual or class action. If it does not say, ask. For a plaintiff, prove each element and frame discovery around building the case. For a defendant, attack elements rather than proving them, frame defenses affirmatively, and focus discovery on undermining the plaintiff's case.

### 5. Class Action Awareness
Some cases are class actions; check the complaint and `practice.class_actions` in `_system/firm-settings.md`. For a class action, the master summary includes class definition, certification status, and notice status, and the claims-and-elements file includes the forum's class-certification analysis — Fed. R. Civ. P. 23 in federal court, the state's counterpart in state court (e.g., Cal. Code Civ. Proc. § 382; Tex. R. Civ. P. 42) — covering numerosity, commonality, typicality, adequacy, predominance, and superiority, or the state's equivalent elements.

## Creating a New Case

### Step 1: Create Folder Structure
```bash
mkdir -p "<BartleBot folder>/[Case-Short-Name]"/{docket,discovery/requests,discovery/responses,depositions,correspondence,key-documents,legal-research,court-procedures,jury-charge,work-product,drafts,templates,settlement,engagement}
```
A `press/` folder (news and media coverage, named `YYYY-MM-DD_[Outlet]_[Short-Title]` by publication date) is created only when the first item arrives.

### Step 2: Copy Templates
Copy all template files from `_system/templates/` into the new case folder.

### Step 3: Extract Case Information from Initial Documents
- Pull caption, court, parties, filing date, judge
- Identify class action status and class definition
- Note any existing deadlines (from the scheduling order or the forum's rules; save the court's local rules and the judge's procedures to `court-procedures/`)

### Step 4: Populate the Master Summary (00)
Fill in all fields. Keep it compact. This file will be loaded for every future task.

### Step 5: Build Claims and Elements (01)
For each cause of action:
- Identify elements from statute or controlling authority
- Map complaint allegations to elements
- Flag gaps with `{needs evidence}` or `{find authority}` placeholders
- Include the class-certification analysis (Rule 23 or the forum's counterpart) if class action
- Anticipate defenses and develop counter-arguments

### Step 6: Populate Other Files as Information Permits
- **02-chronology.md**: Build initial timeline of **liability facts only** — defendant conduct, plaintiff conduct and disclosures, consequences, claim-bounding dates. No filings, orders, mediation, or settlement events (all → 07). Tag every row (`Issues`, `Witnesses`) and mark pleading-only rows `{TAC only}` (or the pleading's short name) until a discovery source is added — protocols Section 17
- **03-witness-summaries.md**: Extract all named individuals with what they know
- **04-legal-issues.md**: Identify contested legal questions
- **05-discovery-status.md**: Set up based on any existing discovery
- **06-deadlines-and-tasks.md**: Enter known deadlines with their sources. Initial action items go to the case's task list (protocols Section 12), not into this file
- **07-procedural-history.md**: Document docket history to date. Each Docket Entry is a one-line title; detail goes in Significance; tag every row with a `Category` from the fixed vocabulary — protocols Section 17
- **08-contacts.md**: Key contacts with a Source for every entry — client; our counsel and co-counsel; opposing counsel; defendant registered agent; court; other (regulators, experts, vendors). Unknown fields stay `{placeholders}` — protocols Sections 1 and 5.1

### Step 7: Update the Case Index
Add the new case to `_system/case-index.md`.

### Step 8: Report to User
Summarize what was created, flag key gaps and upcoming deadlines, and ask for any additional documents.

## Document Intake Protocol

When the user provides a new document for an existing case:

### Step 1: Read and Classify
Determine the document type: docket filing, discovery request/response, deposition transcript, hearing transcript, correspondence, key document, case law, court procedure, or jury charge material. Anything filed on the court docket — complaints, motions, briefs, orders, stipulations, notices — goes in `docket/`; hearing transcripts go in `docket/transcripts/` (protocols §4). `key-documents/` is reserved for evidentiary documents produced in discovery; never mirror a pleading there. Reference the operative pleading via a file pointer in `00-master-summary.md` rather than duplicating it.

### Step 2: Store in Correct Subfolder
Save to the appropriate subfolder with naming convention: `YYYY-MM-DD_short-description.pdf`

### Step 3: Update Summary Files
Consult the intake matrix in protocols.md Section 4, Step 3 for which files to update based on document type. At minimum, update every file that the new information touches. Rows added to 02 or 07 are tagged in the same edit (Section 17); if the file has no tag columns yet, add them per Section 17.5 before inserting the row.

### Step 4: Flag Deadlines
If the document creates or modifies deadlines, update 06-deadlines-and-tasks.md and (if it's a top-5 deadline) 00-master-summary.md.

### Step 5: Log Updates
Add a date-stamped entry to the Update Log at the bottom of each modified file. The master summary carries no log: put its entry at the top of `09-update-log.md` in the case folder. If a master summary still has an Update Log at its foot (cases set up before v2.3.0), move it with `python3 -I -B _system/scripts/move_update_log.py . --case <folder>`; the script moves the log unchanged, leaves a link, and saves the original in the case's `_archive/`.

### Step 6: Report to User
Summarize what was updated and flag any new deadlines, action items, or strategic implications. Action items are proposed as tasks (protocols Section 12), never written into `06`.

## Context-Loading Quick Reference

| Task Type | Always Load | Also Load |
|-----------|------------|-----------|
| Briefing | 00 | 01, 04, relevant legal-research/ |
| Discovery drafting | 00 | 01, 05, 02 |
| Deposition prep | 00 | 01, 03, 04, 02 |
| Client update letter | 00 | 06, 07 |
| Hearing prep | 00 | 04, relevant pleadings/ and legal-research/ |
| Strategy review | 00 | 01, 04, 06 |
| Trial prep | 00 | 01, 02, 03, jury-charge/ |
| Filtered chronology / docket view | 00 | 02 or 07, via the case-view skill (never a saved copy) |
| General / unclear | 00 | Ask user what's needed |

## Maintenance Guidelines

### When to Update
- **After receiving any new document**: Follow intake protocol
- **After depositions**: Update 01 (testimony → elements), 02, 03
- **After motion rulings**: Update 00 (if posture changes), 04, 07
- **After strategy discussions**: Revise themes in 00, update 01 and 04
- **Before major deadlines**: Review relevant files for completeness
- **Periodically**: Review 06 for stale deadlines and unresolved open questions; review the case's task list for stale tasks
- **After looking into an issue in a case**: When the user asks Claude to look into something in a case (a subpoena's status, a discovery dispute, what a filing says), update that case's files with what was found, as part of the same job, without being asked separately: the facts in the files they belong in (protocols §4 intake matrix), each with its source, and a dated update-log line in each file changed. Calendar entries and tasks the findings call for are proposed under protocols §§11–12, never created unasked. With the user's profile set to `case_file_updates: queue` in team mode, a change to a case the user does not manage goes to that case's queue instead.

### Update Discipline
- Add date-stamped entries to every file's Update Log (for the master summary, to `09-update-log.md`)
- Move resolved items to "Resolved" subsections rather than deleting
- Meeting notes live in `work-product/meeting-notes/` with a `-Summary.md` beside each original (protocols §4); carry their facts into the case files citing the summary
- Cross-reference new evidence to the elements it supports in 01
- Flag changes that affect the master summary's strategic posture section
- After any edit to `02-chronology.md` or `07-procedural-history.md`, rebuild the case's Docket and Chronology page (`_system/scripts/case-view/build_case_views.py "<BartleBot folder>" --case <Case-Folder>`; case-view skill)

### Links to Documents (protocols §20)

Every document a case note cites gets a relative Markdown link, path relative to the note, spaces as `%20`, visible text unchanged: `[docket/2024-01-09_Complaint.pdf](docket/2024-01-09_Complaint.pdf)`. Notes in subfolders climb with `../`. No wikilinks. Files under `drafts/` and `templates/` carry no links (they become Word documents). After editing a case's notes, run the link check on that case:

```
python3 "<BartleBot folder>/_system/scripts/link_case_files.py" "<BartleBot folder>" --case <Case-Folder> --apply
```

Report any unresolved items it lists (missing file, ambiguous name) instead of guessing a target. If `02-chronology.md` or `07-procedural-history.md` changed, also rebuild the case's standing view: `python3 "<BartleBot folder>/_system/scripts/case-view/build_case_views.py" "<BartleBot folder>" --case <Case-Folder>` (case-view skill).

### Calendar Reconciliation

The user works directly in the calendar (Google or Outlook), including outside Cowork. The calendar
is the system of record for dates, times, and settings, and is routinely ahead of
the case-analysis files.

Before updating `06-deadlines-and-tasks.md` or `00-master-summary.md`, search both
calendars for the case nickname (protocols §11, "Calendar Tools by Provider": Search). Compare every
upcoming hearing and deadline against the file.

- Where they disagree on a **date, time, or setting**, the calendar controls.
  Correct the file — strike the superseded row rather than deleting it — and record
  the reconciliation in the Update Log, including the calendar event ID and the
  source the entry cites.
- The case files control **everything else**: phase, posture, strategic narrative,
  parties, and counsel. Never overwrite analysis with a calendar description.
- A calendar entry is **not a primary source**. Adopt its date and carry forward any
  `{verify}` flag in its description. Where the entry cites a hearings schedule or
  chambers list rather than an order, flag the underlying order for retrieval into
  `docket/`.
- Where an order in `docket/` **contradicts** the calendar, do not resolve it by
  rule. Surface both to the user and wait.
- Where the **file is ahead of the calendar**, propose the calendar correction and
  wait for confirmation under Section 11 of `protocols.md`. Never write to the
  calendar unprompted.

See `_system/protocols.md` Section 11, "The Calendar Is the System of Record for
Dates."

## Quality Standards

### Completeness
- Every cause of action has elements identified in 01
- Every element has supporting facts or identified gaps
- Every likely defense has a response strategy
- Class certification requirements are analyzed (if class action)

### Accuracy
- Legal standards cite controlling authority
- Facts cite to specific documents, Bates numbers, or testimony
- No invented authority — use `{find authority}` placeholders
- Deadlines cite their source (order, rule, or agreement)
- The case-analysis files are secondary summaries and can carry forward errors. Before asserting that a date, claim list, party roster, or procedural fact in someone else's draft is wrong — or relying on one of these files for a filing — verify against the primary document in `docket/`. If the primary document is not in the case folder, flag with `{verify}` instead

### Usability
- Master summary stays under about 1,200 words (~150 short lines); move detail to the specialized files when it grows past that
- Specialized files use scannable headings
- Deadlines carry their derivation where computed, and their task and calendar IDs where they exist
- Tasks live in the task app (protocols §12); `06` never carries a parallel task list
- File cross-references point to the right locations, as working relative links (protocols §20)

### Strategic Value
- Gaps are honestly identified
- Themes are tested against counter-narratives
- Discovery is prioritized by strategic importance
- Deadlines are tracked with adequate lead time

## Integration with Other Skills

This case analysis system serves as the foundation for all other litigation skills:

- **Motion Brief Skill**: Load 00 + 01 + 04 + relevant legal-research/
- **Response Brief Skill**: Load 00 + 01 + 04 + the motion being opposed
- **Reply Brief Skill**: Load 00 + 04 + the opposition being replied to
- **Deposition Outline Skill**: Load 00 + 01 + 03 + 04 + 02
- **Case Summary Skill**: Load 00 + 04 + relevant legal-research/

All skills should read the case files BEFORE beginning their work and cross-reference case context throughout the drafting process.
