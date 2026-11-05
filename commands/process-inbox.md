---
name: process-inbox
description: Process new documents in the Claude Cases/_inbox folder (solo mode) or attached in chat (team mode). Identifies each document, files it in the correct case folder, updates case analysis files, creates todo items and calendar deadlines, and moves processed documents to _processed. Use when new filings, correspondence, or case documents have been added to the inbox.
---

# Process Inbox

Check the `Claude Cases/_inbox` folder for new documents and process each one according to the system protocols.

## Team Mode: Documents Come Through Chat

When `_system/firm-settings.md` sets `team.mode: team`, documents arrive as attachments in the user's own chat ("file this," or this command with attachments), not through the shared `_inbox/`. Follow the team-mode skill, "Chat Intake," for each document:

1. **Claim it** with `team.py intake-mark` before anything else. Already seen: report who handled it and when, and skip it.
2. **Identify it** as Step 1 says. If the case cannot be identified, ask in chat.
3. **Acting manager of that case:** save the document into the case folder and run Steps 2–4 as written, then `team.py intake-done`. There is no `_processed/` move.
4. **Anyone else:** save the document into the case's `_queue/` with a `file-document` suggestion naming the destination (Step 2's subfolder and file name) and every case-file update Step 3 would make; then `team.py intake-done` with the queue path. Calendar deadlines and add tasks now (Step 4), after the duplicate check, with a NOTICE for each.
5. **Report** as Step 6 says, adding what was queued and for whom.

**The shared `_inbox/` in team mode:** process it only if the user is the firm-wide manager (or the firm-wide backup while the manager is away), using the same claim-and-route steps; the report reminds whoever left the files to send documents through chat. Anyone else who runs this command with no attachments is told to attach the documents.

## Step 1: Scan the Inbox

List all files in the `Claude Cases/_inbox` folder. For each document:

1. **Identify the document** — Read the document and determine:
   - What type of document it is (court order, motion, brief, correspondence, discovery, exhibit, meeting notes, etc.)
   - Which case it belongs to (by case name, case number, or party names)
   - The date of the document
   - Any deadlines or action items triggered by the document

2. **Summarize findings** — Before processing, present the user with a brief summary of each document found and the planned action for each. Wait for confirmation before proceeding, unless the user has indicated to process all automatically.

## Step 2: File Each Document

For each identified document:

1. **Locate the correct case folder** in the Claude Cases directory.
2. **Determine the appropriate subfolder** per `_system/protocols.md` Section 1. Anything filed on the court docket — complaints, motions, briefs, orders, stipulations, notices — goes in `docket/`. `key-documents/` is for evidentiary documents produced in discovery only; never file a pleading there. News and media coverage of the case (articles, screenshots, press releases) goes in `press/`, named `YYYY-MM-DD_[Outlet]_[Short-Title]` by publication date; create the folder if it does not exist.
3. **Copy the document** to the correct location using the appropriate naming convention:
   - **Docket filings**: `YYYY-MM-DD_[DocumentType]_[Description].[ext]`
   - **Case law (judicial opinions)**: `[Case Name].[ext]` — Use the short case name as it appears on the opinion (e.g., `Smith v Facebook Inc.pdf`). If two opinions share the same case name, add a court parenthetical to distinguish them (e.g., `Smith v Facebook Inc (ND Cal).pdf` and `Smith v Facebook Inc (9th Cir).pdf`). Do not use Westlaw download numbers or other numeric prefixes.
4. **Meeting notes**, in any format (Markdown or text, Word, scanned or native PDF, email, transcript, or a photo of handwritten notes): file the original unchanged in `work-product/meeting-notes/` as `YYYY-MM-DD_[Topic]_Meeting-Notes.<ext>` (meeting date) and write `YYYY-MM-DD_[Topic]_Meeting-Notes-Summary.md` beside it — a **File:** link to the original, date, attendees, a short summary, decisions, action items (owner and date where stated), and facts for the case files with their sources. OCR scans and photos; mark anything unreadable `{illegible}`. Protocols §4, "Meeting notes."
5. **Case law filing location**: File judicial opinions in the `legal-research/` subfolder(s) for each legal issue the opinion addresses. A single opinion may be filed in multiple issue subfolders if it is relevant to multiple issues (e.g., an opinion addressing both CMIA and constitutional privacy claims should be filed in both `cmia-medical-privacy/` and `constitutional-privacy/`). Also create or update a case summary in `legal-research/case-summaries/`.

## Step 3: Update Case Files

For each processed document, check whether it triggers updates to existing case analysis files:

1. **Master summary** — Does this document change the case status or posture?
2. **Chronology** — Add any new **liability facts** (defendant conduct, plaintiff conduct and disclosures, consequences, claim-bounding dates) to the timeline. Do NOT add procedural, mediation, or settlement events (filings, court orders, motions, settlement agreements) to the chronology — those belong in `07-procedural-history.md`. Fill the `Issues`/`Witnesses` tag cells on every new row and add any new slug to the file's Tag Legend (protocols Section 17). Mark a row sourced only to a pleading `{TAC only}`.
2a. **Procedural history** — Add each docket event as a one-line title with detail in Significance, the fixed short-form `Filed By`, the docket number if the court assigns one, and a `Category` from the fixed vocabulary (protocols Section 17.1). If either file has no tag columns yet, add them per Section 17.5 before inserting the row.
3. **Claims and elements** — Does this document affect any claims (new claims, dismissed claims, narrowed issues)?
4. **Legal issues** — Does this document raise new legal issues or resolve existing ones?
5. **Discovery status** — Does this document change outstanding discovery obligations?
6. **Deadlines** — Does this document set or modify any deadlines?
7. **Contacts** — does this document identify new counsel, court staff, or contact details? Update `08-contacts.md`.

Update the relevant files with the new information. Every reference to the filed document is a relative Markdown link to its new location (protocols §20): `[docket/2026-10-29_Reply-ISO-Petition.pdf](docket/2026-10-29_Reply-ISO-Petition.pdf)` from a root note, `../` from a note in a subfolder. When the case's notes are updated, run the link check on the case — `python3 "<Claude Cases>/_system/scripts/link_case_files.py" "<Claude Cases>" --case <Case-Folder> --apply` — so earlier mentions of the document are linked too. If the chronology or procedural history changed, rebuild the case's standing view (`_system/scripts/case-view/build_case_views.py "<Claude Cases>" --case <Case-Folder>`; case-view skill).

## Step 4: Update Todo Items and Calendar

Based on the document analysis:

1. **Identify action items** triggered by the document:
   - Response deadlines (e.g., 14 days to respond to a motion, 30 days to answer)
   - Discovery obligations (production deadlines, deposition scheduling)
   - Hearing dates
   - Filing requirements
2. **Create or update Todoist tasks** for each action item, in the case's Todoist project, following the **Todoist Task Protocol** in `_system/protocols.md` Section 12 (P2 by default; present the task table for confirmation first). Do not add task bullets to `06-deadlines-and-tasks.md` — that file carries deadlines and open questions only.
3. **Create or update calendar entries** following the **Calendaring Protocol** in `_system/protocols.md` Section 11. Before creating anything, search the calendar for existing entries the document reschedules, vacates, or postdates, and reconcile them per "Reschedules and Vacated Deadlines" — a later document that touches a calendared date is the trigger to confirm the entry still matches.
   - Calendar selection, titles, colors, and reminders are as Section 11 specifies. **Present the Section 11 confirmation table and wait before creating anything.**
4. **Flag urgent items** — If any deadline is within 7 days, highlight it prominently.

## Step 5: Move to Processed

After successfully processing each document:

1. Move the original file from `_inbox` to `_processed`.
2. If the `_processed` folder does not exist, create it.

## Step 6: Report

Present a processing report to the user:

- **Documents processed**: List each document with its type, case, and where it was filed (for meeting notes, the original and its summary).
- **Case files updated**: List which case analysis files were modified and what changed.
- **Links**: The link check's totals for each case, and any unresolved item it reported.
- **Action items created**: List new Todoist tasks and calendar entries with their deadlines.
- **Urgent items**: Highlight anything requiring immediate attention.
- **Issues**: Note any documents that could not be identified or processed and need manual review.
