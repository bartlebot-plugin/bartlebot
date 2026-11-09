---
name: close-case
description: Close a case that is over — confirm the dismissal or judgment is final, handle protective-order document returns, draft the termination-of-engagement letter from the firm template, delete future calendar events and open tasks (Todoist or the task list), turn off monitoring, update the case index and dashboard, write the closing entries, and move the folder to zz_closed/. MANDATORY TRIGGERS — close the case, close out, closing checklist, termination of engagement, disengagement letter, archive the case, case is over, dismissal is final, wrap up the case. Every deletion, the letter, and the folder move wait for the attorney's approval.
argument-hint: '<case short name and any special instructions>'
---

# Closing a Case

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

## Running This Skill

Close the case below, following `_system/protocols.md` Section 19 Steps 1–7 in order.

**Case:** named in the user's request (when the skill is typed as a command, it appears after this file as ARGUMENTS).

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before starting. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Only the acting manager closes a case: it moves the folder and removes calendar entries and tasks. Anyone else is told who manages the case. The case-index change goes to the firm queue unless the user is the firm-wide manager, and every follower removes the case from their own profile (the roster reports any who have not). Solo mode: no change.

## Steps

1. Load the case: `00-master-summary.md`, `06-deadlines-and-tasks.md`, `07-procedural-history.md`, `05-discovery-status.md`, `08-contacts.md`, `docket/`, `settlement/`, `engagement/`. If a "Closing" entry already exists in `06-deadlines-and-tasks.md`, resume from the last completed step and say so.
2. Step 1 — confirm the case is over. Show the table. If anything is open, stop and report; continue only on the attorney's instruction.
3. Step 2 — protective orders and produced documents. Record the requirements in `05-discovery-status.md`; draft the certification and the return-or-destroy request letter where the orders call for them. Pause before anything is destroyed or sent.
4. Step 3 — draft the termination-of-engagement letter from `Termination of Engagement Letter.dotx` into `correspondence/`. Pause; the attorney sends it.
5. Step 4 — list future calendar events, the case's open tasks (per `tasks.app`), and monitors; pause for approval before each deletion; then delete, archive the Todoist project (Todoist only), strike the file entries.
6. Step 5 — case index to Closed; rebuild the dashboard.
7. Step 6 — flag the website question; draft nothing.
8. Step 7 — final entries and the closing log; pause before the folder moves to `zz_closed/`; then move it and record the new path.
9. Report as the sections below describe, ending with the letter's full Windows path in a code block.

Nothing is deleted, sent, or moved without the attorney's explicit approval at that step.

---

Walks `_system/protocols.md` Section 19 ("Closing a Case") Steps 1–7 in order for one case. Read Section 19 first; it is the governing text and this skill does not restate every rule. Sections 11 and 12 govern the calendar and task confirmation workflows.

**Nothing is deleted, sent, published, or moved on the skill's own initiative.** The skill pauses for the attorney's approval before each deletion (calendar events, tasks and any Todoist project, news alerts and scheduled tasks), before the termination letter goes out, and before the folder moves to `zz_closed/`. Present the proposed action as a table, wait for explicit approval, then act, then log.

Closing begins only when the case is over: a signed dismissal order or final judgment, or the forum's equivalent (e.g., in Texas state court, a notice of nonsuit, effective on filing), has ended the case, and no appeal, post-judgment motion, or settlement obligation remains open. If Step 1 does not clear, stop and report what is still open.

## Inputs

- The case short name (the folder name under the BartleBot folder).
- Read `00-master-summary.md`, `06-deadlines-and-tasks.md`, `07-procedural-history.md`, `05-discovery-status.md`, `08-contacts.md`, and the `settlement/` and `engagement/` folders. Read `docket/` for the dismissal order, judgment, or the forum's equivalent (e.g., a notice of nonsuit).
- The closing log. Keep a running "Closing — [date]" entry in `06-deadlines-and-tasks.md` and add to it after every step, so an interrupted close can be resumed from the log.

## Step 1: Confirm the case is over

Check each item in Section 19 Step 1 and show the result as a table (item, evidence, file path, status). The signed dismissal order, judgment, or forum equivalent (e.g., a file-stamped notice of nonsuit) must be in `docket/`; name the file. State the date each post-judgment deadline ran or was waived, with the rule or settlement clause. List every settlement obligation and where its performance is recorded. Trust disbursement and the billing-system project are handled by accounting outside this system: record the date accounting confirmed disbursement, or `{disbursement not yet confirmed}`; do not perform either step.

Anything unverified is a `{placeholder}` in the table, not a guess. **PAUSE** if any item is open; closing continues only on the attorney's instruction.

## Step 2: Protective orders, confidentiality agreements, and produced documents

1. Search `docket/`, `discovery/`, `settlement/`, and `engagement/` for every protective order, confidentiality stipulation, clawback or ESI order, and settlement clause that addresses the handling of documents at the end of the case. Read each one; do not rely on the chronology's description.
2. For each, record in `05-discovery-status.md` what it requires: return or destruction, the deadline, whether certification is required, and whether counsel may keep an archival copy of pleadings and work product. Cite the paragraph.
3. **Material we received.** List every designated document and every holder — the firm, experts, vendors, co-counsel — from `05-discovery-status.md`, `03-witness-summaries.md`, and `08-contacts.md`. Propose the return-or-destroy actions and the certification letter; draft the certification when the order requires one.
4. **Material we produced.** If the order allows it, draft the letter to opposing counsel requesting return or destruction of the client's produced documents (letterhead, convert-to-word skill, conventions Part B).
5. If no protective order or document-handling clause exists, say so in the closing log entry.
6. Note every continuing confidentiality obligation on the firm or the client (a settlement confidentiality clause, for example) for Steps 3 and 6.

**PAUSE** before any document is destroyed or any letter is sent.

## Step 3: Termination-of-engagement letter

Draft from `Termination of Engagement Letter.dotx` — the firm's copy in `_system/templates/` when one exists, otherwise the plugin's generic `references/templates/` version (conventions §15, template lookup); resolve any firm placeholder left open in the generic version. The template is a complete letter on firm letterhead, not a `{BODY}` frame: do not convert markdown into it. Copy it to `correspondence/YYYY-MM-DD_Termination-of-Engagement_[Client].docx` and edit in place with python-docx or XML surgery (conventions Part C):

- **Optional paragraphs** are marked with a bracketed label at the start — `[Settlement:]`, `[Release:]`, `[Continuing obligations:]`, `[Protective order:]`, `[Taxes:]`, `[Matters we are not handling:]`. Delete every optional paragraph that does not apply; strip the label from every one that stays.
- **Fill-ins** are in braces. Choose one alternative wherever the template offers `{a | b}` and delete the rest; fill every other brace from the record — `{Caption}`, `{Case No.}`, `{Court}`, `{Name}`, `{addressee}`, `{METHOD}`, `{Defendant}`, dates, amounts, released parties, scope of release, continuing obligations. Amounts and dates come from the settlement agreement and the closing statement in `settlement/`, never from memory. Where the record is silent, leave `{placeholder}` and list it in the report.
- **Date and recipient.** Fill the bound "Publish Date" control per conventions §24 and the continuation header's Recipient control with the client's name per §28, then run the §24 one-date check (which also confirms no `[Recipient]` remains).
- The letter must cover Section 19 Step 3 items 1–8: the enclosed order or judgment and its effect in plain terms (with or without prejudice; whether the client can refile); the end of the representation as of the letter's date; the outcome and the disbursement date once accounting confirms it; continuing obligations and the released claims; the tax-adviser recommendation (no tax advice); anything open that the firm is not handling, and who is responsible for it; the file-retention commitment — **at least five years from the date of the letter**, never a longer promise — and how to ask for a copy or the return of originals; thanks. Add the protective-order sentence from Step 2 if an order applies.
- The template's cc: block names the firm's partners; leave it. Enclosures: the signed order, judgment, or filed notice of nonsuit; the fully signed settlement agreement if there is one.

Deliver the draft to `correspondence/` and give its full path. **PAUSE.** The attorney reviews and sends the letter. Once sent, log it in the case's Mailing Log and the closing log.

## Step 4: Calendar, tasks, and monitoring

1. **Calendar.** List every future event for the case on every calendar named in Section 11, using the case's calendar nickname and tags: date, title, calendar, event ID. Present the table with Action = `DELETE` for each. **PAUSE** for approval, then delete the approved events. Past events stay (Section 11). Log each deletion with its event ID in the closing log.
2. **Tasks** (per `tasks.app` in `_system/firm-settings.md`). List every open task for the case (title, due date, priority, task ID), then **PAUSE** for approval.
   - **Todoist:** the open tasks in the case project. Delete the approved tasks and archive the project. Remove the project's row from the Section 12 table in `_system/protocols.md`.
   - **Task List:** the task-list skill's Find (`case` = the case folder, `status` open). Delete the approved documents in one batch, per that skill.
   - **`none`:** nothing to list or delete; say so in the closing log.

   Record the closing date beside the case in the case-index Closed row (Step 5).
3. **Monitoring.** Identify every alert, scheduled task, and saved search set up for the case — the Google News alerts `/bartlebot:open-case` suggested, any scheduled task (a weekly docket check, for example), and any other monitor named in `00-master-summary.md` or the closing log. Present the list. **PAUSE** for approval, then turn off or delete the ones the attorney approves; where the skill has no tool for an alert (Google Alerts, for example), give the attorney the exact steps instead.
4. In `06-deadlines-and-tasks.md`, strike completed or vacated entries with `~~strikethrough~~`; do not delete rows (Section 11).

## Step 5: Dashboard and case index

1. In `_system/case-index.md`, move the case's row from Active to Closed with the disposition and the date closed. Remove the case from any group in the group table.
2. Rebuild the case dashboard with `/bartlebot:case-dashboard` so the closed case no longer appears (the dashboard skips `zz_closed/`). If the dashboard is refreshed by a scheduled task, say that the next refresh will drop the case.
3. Do not hand-edit `cm-lookup-data.json`; the folder path updates through the sync process.

## Step 6: Firm website (flag only)

Flag for the attorney whether to add the result to the firm website. Before anything is drafted, check (a) any settlement confidentiality clause, which may bar disclosing the amount or the terms; (b) whether the client consents; and (c) the advertising rules of the governing state bar for statements about past results `{verify the current rule before drafting}`. Never draft or post website content without the attorney's instruction.

## Step 7: Final case-file entries and archive

1. Add a final entry to `00-master-summary.md` (Posture: CLOSED, disposition, date) and to `07-procedural-history.md`. Complete the closing log entry in `06-deadlines-and-tasks.md`: each step above and its result, with file paths, event and task IDs, and the letter's send date.
2. Process anything left in `_inbox` for the case. List working files in `drafts/` the case no longer needs and propose moving or deleting them. **PAUSE**; the attorney decides.
3. **PAUSE** before the move. Then move the entire case folder to `zz_closed/[Case-Short-Name]/` (`mv` on the mount; create `zz_closed/` if it does not exist). Do not rename or reorganize the folder's contents. Record the new location in the case-index Closed row.
4. Closed folders are read-only for ordinary work. Reopening a case (to enforce a settlement, for example) means moving the folder back and logging the reopening in the master summary.

## Report

End with: the Step 1 table; what was returned, destroyed, or certified under Step 2; the letter's path and send status; the calendar events, tasks, and monitors deleted (IDs); the case-index and dashboard status; the website flag; the new folder path; and every `{placeholder}` still open. Full Windows path of the letter in a code block.

## Integration

- `/bartlebot:open-case` sets up what this skill takes down: the case's tasks (and Todoist project), calendar deadlines, and news alerts. Its summary in `00-master-summary.md` and the Section 12 table are the inventory to work from.
- `bartlebot:convert-to-word` and its `word-document-conventions.md` (§24 date control, Part B letterheads, Part C XML editing) govern the letters in Steps 2 and 3.
- `bartlebot:case-dashboard` / `/bartlebot:case-dashboard` rebuilds the dashboard in Step 5.
- `_system/protocols.md` Sections 11, 12, and 19 control; where this skill and the protocols differ, the protocols win.
