---
name: timesheets
description: Generate draft attorney time entries from email correspondence, calendar events, and daily work activity. MANDATORY TRIGGERS — timesheet, time entries, time sheet, billable hours, generate timesheets, draft time entries, log time, billing entries, timekeeper writeup, assistant summary. Use for any task involving reading emails or calendar data and producing structured time entries for attorney billing. Two modes — (1) Timekeeper Writeup for attorneys drafting their own entries from their daily activity, and (2) Assistant Summary for support staff drafting entries from an attorney's copy mailbox. Also triggers when a user asks to review, edit, or finalize a previously generated timesheet draft.
---

# Timesheets

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

Generate draft attorney time entries by analyzing email correspondence, calendar events, and Cowork usage, then output a formatted Excel spreadsheet for human review before it is posted to the firm's billing system.

## Firm Configuration

Read `_system/firm-settings.md` first. Its `billing:` block says how this firm bills:

| Key | Meaning |
|---|---|
| `system` | `freshbooks` (the full workflow below) or `none` (draft the Draft Time Entries sheet only; skip the posting-gap check, the FreshBooks Upload sheet, and the lookup data) |
| `lookup_file` / `lookup_sheet` / `sync` | Where the projects, services, and people lookup lives (default `_system/cm-lookup-data.json`), the spreadsheet it is synced from, and the sync tool (e.g., `n8n`) |
| `general_project` / `general_project_id` / `general_client_id` | The firm's general or administrative project, used when no billable matter fits |
| `confirmation_sender` | The address that sends "Timesheet posted:" confirmation emails |
| `submit_path`, `file_request_url` | How reviewers post an approved sheet |
| `timesheet_assistants` | The file listing assistants who draft time for attorneys (default `_system/timesheet-assistants.md`) |

Where this skill says "the general project," "the lookup sheet," "the sync workflow," or "the confirmation sender," use these values. A value left `{verify}` is a question for the user, never a guess. A firm with no billing system still gets the draft sheet and the description rules.

## Timekeeper Rules and Master Timesheets

A timekeeper can keep standing rules for their own entries in `_system/timesheet-rules-<Initials>.md` (template: `references/timekeeper-rules-template.md`). **Read that file first on every run for that timekeeper, scheduled or by hand; where it differs from this skill, it controls.** The rules can turn on any of these behaviors, which this skill supports:

| Rule | What it changes |
|---|---|
| **Since the last run** | The period starts where the tracking log's latest entry for the timekeeper stops ("Covered through") and ends at midnight at the start of the run's day; the current day is never included. Each entry is dated to the day the work happened, and a matter's work is combined only within one day. |
| **Chats as a source** | The period's chats with Claude are a work source (Step 2): list them with the past-chats tools (`recent_chats` for the period, `conversation_search` inside a long chat), and count what the timekeeper asked for, reviewed, decided, or revised, and for which matter. Skip unattended scheduled runs and work already written up; leave out work that only set up or maintained BartleBot. |
| **Master timesheet** | Supported entries go straight into the timekeeper's own workbook (named in the rules), in the columns the rules name, with Claude's proposed hours in a separate column so the timekeeper's own hours column stays theirs; no draft workbook is built (Step 5). Received-only entries (supported only by email the timekeeper received) are never inserted: they go in a separate table in the report. Formula columns are never typed in. |
| **Duplicate check** | Before inserting, read every master-timesheet row from the day of the work through the day of the run, across all matters. A clear duplicate is listed and not inserted; a possible duplicate is flagged under "Needs your resolution" beside the row it may repeat. |
| **No internal narratives** | A description never narrates communications solely with the firm's own people or co-counsel; it describes the work on the underlying subject matter ("Work on draft opposition to motion to dismiss."). This overrides the "Correspond with" and "Teleconference with" examples in Step 4 for that timekeeper. |
| **Web editor** | When the workbook is open on the timekeeper's computer, or its modified time keeps changing, make the change in the spreadsheet's web editor through the browser instead of stopping, one cell at a time, checking each row after entry. |
| **Weekly consolidation** | On the day the rules name, combine each matter's same-day rows into one (sum the hours, join the descriptions), proposing the merges first and making them only after the timekeeper agrees in the session ("Weekly Consolidation," below). |

A firm with `billing.system: none` and a timekeeper with a master timesheet uses no lookup data and no template workbook. The rules file is the firm's own; Claude edits it only when the timekeeper gives a new standing instruction, dating the change.

## Two Operating Modes

### Mode 1: Timekeeper Writeup
For any timekeeper (attorney or paralegal) drafting their own time entries from their daily activity. This is the default for everyone not listed in `_system/timesheet-assistants.md`.

**Trigger phrases:** "Generate my time entries," "Draft my timesheet," "What did I bill today," or runs on a scheduled trigger (e.g., 5:15 PM Central M-F).

**Data sources (in priority order):**
1. File writes in the share and task completions for the period (research performed, documents drafted, tasks completed)
2. The user's calendar entries for the period (meetings, hearings, calls)
3. The user's sent and received emails for the period

### Mode 2: Assistant Summary
For an assistant listed in `_system/timesheet-assistants.md` drafting time entries on behalf of an attorney from that attorney's copy mailbox (the mailbox listed beside the attorney in that file). Default only for a listed assistant; anyone else can still ask for it explicitly.

**Trigger phrases:** "Generate [attorney]'s time entries," "Draft time entries for [attorney] for [period]," "Prepare [attorney]'s timesheet for last week."

**Data source:** Outlook mailboxes in the assistant's account that receive copies of attorney emails — one per attorney, named in `_system/timesheet-assistants.md` (search its Inbox subfolder).

After timesheets are generated, the assistant moves processed emails to the appropriate subfolders within those mailboxes.

---

## Architecture overview

The firm's lookup data (projects, services, people) lives in the firm's lookup spreadsheet (`billing.lookup_sheet`). The sync workflow (`billing.sync`) copies it to the local lookup file (`billing.lookup_file`, default `_system/cm-lookup-data.json`) on its schedule, and can be triggered manually. This skill reads that local JSON file at the start of each run — no network calls. ---

## Step-by-Step Workflow

### Step 1: Determine Mode and Parameters

First identify the user by the signed-in account email and read `_system/timesheet-assistants.md` (template: `references/timesheet-assistants-template.md`). If the user is listed, default to Assistant Summary and ask which listed attorney(s) and what period; otherwise default to Timekeeper Writeup for the user. If the file is missing, default to Timekeeper Writeup and say the file was not found. An explicit request for the other mode always wins.

Identify from the user's request:
- **Mode**: Timekeeper Writeup or Assistant Summary (default per the paragraph above)
- **Attorney**: Who is the timekeeper? Match against the People tab of the Google Sheet (fetched in Step 4).
- **Date range**: What period to cover? Default to "today" for Timekeeper Writeup (or, when the timekeeper's rules say so, everything since the last run through the end of yesterday), or ask if not specified for Assistant Summary
- **Continuation check**: Before gathering data, check the tracking log (see Step 6) to determine what period was last covered for this attorney. Alert the user if there's overlap or a gap. Start from where the last run ended unless the user specifies otherwise.

### Step 1.5: Posting-Gap Check

Run this before gathering any data.

1. Search Outlook for confirmation emails with subject beginning `Timesheet posted:` from the confirmation sender (`billing.confirmation_sender`), covering the last 30 days. Skip this step when `billing.system` is `none`. Each subject carries the period in the form `Timesheet posted: <Timekeeper> (<start date> to <end date>)`.
2. Read the tracking log and list every sheet generated for this timekeeper in the same window, with its date range and filename.
3. A sheet is **posted** only if a confirmation email names its exact period. Do not infer posting from date coverage alone — a sheet may carry tail rows dated inside an already-confirmed period (see the guard below), so coverage is not proof.
4. If every prior sheet is confirmed posted, proceed with the normal single-day run and open the summary with one line: `Prior sheets confirmed posted through <date>.`
5. If any prior sheet is unposted, run the combined build in Step 5 below and open the summary by naming each unposted sheet and its hours.

**Stop and ask rather than auto-combining** if more than ten sheets are unposted, or if the earliest unposted sheet is more than 30 days old. Either means something larger is wrong with the posting pipeline and a silent 30-day combined sheet is not the right answer.

### Combined build (replaces the Step 5 working-file fill when a gap is found)

- **Contents:** every unposted prior sheet's entries, oldest date first, followed by the current day's newly derived entries. One workbook, posted once. Each row keeps its own date, so FreshBooks books each entry on the correct day.
- **Source of prior rows:** copy all nine columns verbatim out of each unposted `.xlsx` — do not re-derive them. Reviewers edit drafts in Excel before posting, and regenerating would discard those edits. Skip each source file's TOTAL row.
- **Provenance:** append to each carried row's Source column: `Carried forward from <original filename> (unposted).`
- **Filename:** the standard pattern, `[Attorney_LastName]_TimeEntries_[earliest unposted date]_to_[today].xlsx`. No suffix — the posting workflow's filename handling is unverified, so the file that gets posted keeps the conventional name. The suffix goes on the superseded originals instead.
- **Superseded originals:** rename each carried source file to `<original stem>_superseded-<today>.xlsx` in place. They stay in `_references/timesheets/` for audit, renamed so neither the reviewer nor a later run can post them alongside the combined sheet. Double-billing is the hazard this guards against.
- **Metadata:** `date_range_start` is the earliest carried date, `date_range_end` is today. `entry_count` and `total_hours` remain the pre-baked formulas — do not write B8 or B9.
- Then proceed exactly as the normal run does: TOTAL row as a formula, LibreOffice recalc, present for review.

**Guard — project names drift.** The lookup data changes between runs, and a carried-forward row's Project value may no longer match the current Lookup Reference sheet, which silently yields a blank `project_id` that FreshBooks drops while still reporting success. After filling the combined sheet, verify every row's Project and Service against the current Lookup Reference and confirm every FreshBooks Upload row has a non-blank `project_id`, `client_id`, `service_id` and `identity_id`. Flag any row that fails in the run summary; do not post around it silently.

**Guard — tail rows inside a confirmed period.** A carried sheet may contain rows dated inside a period that a confirmation email already covers (for example, the 2026-09-08/09 sheet carries two 9/8-dated rows for emails sent after the 9/8 sheet's cutoff). These are legitimately unposted and should carry forward. Flag them in the summary so the reviewer can confirm they are a tail and not a duplicate: `<n> carried rows fall on dates already confirmed posted — verify these are tail entries.`

**Tracking log.** Record the gap and its resolution: which sheets were unposted, which confirmation email was the last one found, what was carried forward, and what was renamed.

### Step 2: Gather Raw Data

**For Timekeeper Writeup:**
- Use the Microsoft 365 connector to search the user's Outlook sent and received emails for the date range (or, when the profile sets `email_access: web`, read the message lists in Outlook on the web through the browser: protocols §11, "Calendar and email on the web")
- Pull the user's calendar events for the date range with the calendar connector for `calendar_provider` in the user's profile (or `calendars.provider` in firm settings): Google Calendar, or Microsoft 365 for Outlook (protocols §11, "Calendar Tools by Provider")
- Sweep the share for the period's work product. This is the highest-priority data source — it is what shows drafting and research that never generated an email. Run, against the connected BartleBot folder:
  `find "$R" -newermt "<start date> 00:00" -not -newermt "<end date +1> 00:00" -type f \( -name "*.md" -o -name "*.docx" -o -name "*.pdf" -o -name "*.xlsx" \) -printf '%TY-%Tm-%Td %TH:%TM  %p\n' | sort`
  Read any work-product or draft file the sweep returns that bears on the period, and log the case/matter, the write time and the nature of the work before turning to email. Exclude `_system/` maintenance writes, `_references/timesheets/` (this skill's own output) and plugin-build artifacts per the standing not-billed convention.
- Check task completions for the period as a second artifact proxy, per `tasks.app` in `_system/firm-settings.md`. Todoist: `find-activity` with `objectType: "task"`, `eventType: "completed"`, the timekeeper's `initiatorId` from `user-info`, and `dateFrom`/`dateTo` set to the period. Task List: query `tasks` (task-list skill) for `status` done with `completed_at` in the period; the page does not record who checked a task off, so attribute it only where `assignee` is the timekeeper or other sources confirm the work. `none`: skip. A completed per-case task with no file write and no email is work the sweep would otherwise miss.
- **Chats with Claude.** When the timekeeper's rules make chats a source and the past-chats tools are available, review the period's chats as the rules say ("Timekeeper Rules and Master Timesheets"), and name the chats reviewed in the tracking log's Sources line. Otherwise do not look for earlier sessions, and do not emit a per-run flag about their absence — see the standing caveat in Step 6.

**For Assistant Summary:**
- Use the Microsoft 365 connector to search the attorney's copy mailbox named in `_system/timesheet-assistants.md` → Inbox
- Filter to emails within the requested date range

**For both modes:**
- Group emails by conversation thread where possible
- Note the timestamp, sender, recipients, subject line, and a brief content summary for each email
- Note calendar event titles, times, durations, and attendees

### Step 3: Analyze and Categorize

For each item of work identified, determine:

1. **Project**: Match to a project from the lookup data (fetched in Step 4). Read the firm's matching rules — `_system/timesheet-matching-rules.md` when it exists, otherwise the plugin's `references/matching-rules.md` — for project matching rules and subject-matter cues. Every entry must be assigned to a real project — never leave the project blank or label it "UNMATCHED." If the work does not match a specific billable matter, assign it to the firm's **general project** (`billing.general_project`, with its project and client IDs) and mark the entry "Low" confidence so the reviewer can reassign it. If torn between two billable matters, choose the most likely and mark "Low" confidence.

2. **Service code**: Infer the litigation phase from the substantive work, not the medium. Always choose the **most specific** applicable code, and **prefer a motion practice, discovery, hearing preparation, appeal, or settlement code whenever the work relates to one** — even if the activity itself was an email or call. Use the catch-all codes **02 - Internal file and administrative work**, **09 - Communications with counsel and clients**, and **10 - Legal research** only when no substantive phase code fits. Read the matching rules (Step 5) for the full inference rules and any case-group call convention.

3. **Duration estimate**:
   - Sending/receiving a short email: 0.1 hours
   - Reading/sending a substantive email: 0.2 hours
   - Email with attachments requiring review: 0.3–0.5 hours
   - Calendar meeting/call: use the calendar duration, rounded up to nearest 0.1 hours
   - Drafting a document (inferred from attachments or Cowork activity): 0.5–2.0 hours depending on complexity
   - If explicit duration is mentioned anywhere, use that instead
   - Always round UP to the nearest 0.1 hours

4. **Grouping**: Consolidate aggressively. Combine **all** of a day's work on the same case into a **single entry** whenever it can share one service code — sum the time and write one description covering the day's activity on that matter. Do not split out each email or task. Create more than one entry for a case on the same day only when there are two or more genuinely significant tasks that belong to different service codes (e.g., drafting a discovery motion and separately drafting a settlement-approval brief on the same case the same day). A 3-email thread about discovery in one case = one entry; five emails plus a call on the same matter the same day = one entry, not six.

5. **Date**: Date each entry to the day the work was done: the day a file was written, a meeting was held, an email was sent, or a task was completed. Never date work to the day of the run. When a run covers more than one day (a missed run, a weekend, a catch-up), each day gets its own entries; a day's work is never folded into another day's entry.

6. **Work shown only by a received email** (Timekeeper Writeup only): an item whose only evidence is an email the timekeeper received, with no reply, file write, calendar entry, or completed task behind it, does not go on the Draft sheet. Receiving an email does not show that the timekeeper read it or did anything about it. List these items in a separate table in the run summary (Step 6), and add one to the sheet only when the timekeeper says to.

### Step 4: Draft the Time Entries

For each entry, construct the fields:
- Date
- Attorney (full name, looked up from the People data fetched in Step 4)
- Project (FullName from the Projects data)
- Service (full service name from the Services data)
- Hours (decimal, rounded to 0.1)
- Description (using the note formatting conventions below)

**Description format rules:**
- Begin each clause with a present tense verb (Conference, Teleconference, Prepare, Draft, Review, Attend, Research, Analyze, Correspond)
- Use "re:" for subjects, never "about" or "regarding"
- Separate different work activities with semicolons
- First clause starts with a capital letter; after semicolons, continue lowercase
- End each entry with a period
- Use full names for attorneys and co-counsel mentioned; omit or generalize names of clients, witnesses, and opposing parties unless their role is clear from context
- Do NOT include the project/case name in the description (it's already in the Project column)

**Abstraction standard — critical:** Descriptions must be written at a level of abstraction that shows a reviewing court the work was reasonable and necessary, without revealing attorney strategy, thought processes, or work product. The goal is to identify the type of work and the subject matter, not to narrate the substance of what was learned or decided.

- ✅ "Correspond with Jane Roe and opposing counsel re: mediation." — identifies work type and subject
- ❌ "Correspond with Jane Roe re: whether to accept defendant's mediation proposal given weakness of damages theory." — reveals strategy
- ✅ "Review minute order re: status conference; correspond with Jane Roe and Pat Lee re: status report." — clear, non-revealing
- ❌ "Review minute order re: miscalendared status report deadline; correspond with Jane Roe re: error in case calendar." — reveals internal error
- ✅ "Draft supplemental brief re: preliminary approval." — sufficient
- ❌ "Draft supplemental brief addressing court's concern that settlement fund is too small relative to alleged damages." — reveals strategic vulnerability
- ✅ "Correspond with potential class member re: case status and participation." — sufficient for client outreach
- ❌ "Correspond with [named witness] re: [project name] case facts; transmit text message re: case participation." — too specific about witness identity and facts

When in doubt, ask: "Would this description help an opposing party or a fee objector identify a vulnerability or strategic decision?" If yes, abstract further.

**Example entries:**
- "Teleconference with Jane Roe, John Smith and co-counsel re: case status update."
- "Teleconference with counsel re: preliminary approval; draft supplemental brief re: preliminary approval; correspond with opposing counsel and Jane Roe re: settlement administration."
- "Review minute order re: status conference; correspond with Jane Roe and Pat Lee re: status report."
- "Correspond with Pat Lee re: motion to dismiss hearing; review stipulation and order re: continued hearing date."
- "Correspond with potential class member re: case status and participation."

### Step 5: Read lookup data, build the template, fill in the entries

**Master timesheet.** When the timekeeper's rules name a master timesheet, skip this step's template workbook: insert the supported entries into the master timesheet as the rules say (duplicate check first), give the received-only entries as a separate table, and go to Step 6.

⚠️ CRITICAL — TEMPLATE-COPY WORKFLOW. The structural skeleton lives at `_system/templates/timesheet-template.xlsx` — a four-sheet workbook with Lookup Reference populated from the firm's lookup spreadsheet (via the sync workflow into the local lookup file). On each timesheet run, the skill refreshes the template only if the underlying JSON has changed, then copies the template to the working file and fills in entries. Do NOT inspect prior timesheet files in `_references/timesheets/` for structural cues — older files there may have been generated under earlier broken versions of this skill. The canonical template and the build script are the only sources of truth for structure.

⚠️ Do NOT attempt to make HTTP calls to fetch lookup data. Cowork's sandbox blocks outbound traffic to sync services and Google APIs. If the lookup file is missing or stale, the fix is for the user to trigger the sync workflow — not to bypass it from inside the skill.

⚠️ CRITICAL: The spreadsheet MUST contain exactly four sheets with these exact names: "Draft Time Entries", "FreshBooks Upload", "Metadata", "Lookup Reference". These names are machine-read by the posting workflow. Do not rename, reorder, omit, or add sheets. Do not use alternative names like "Run Notes", "Summary", or "Upload Data".

**Procedure:**

1. **Refresh the canonical template (only if stale), then copy it to the working file.**

   **Freshness check (advisory only):** before running the script, read the `generated_at` timestamp inside `cm-lookup-data.json`. If it is more than 48 hours old, the daily sync may not be running — warn the user, tell them the lookup data may be missing recently added matters, and ask whether to proceed or trigger the sync first. This check never forces a template rebuild; rebuilds remain driven solely by the content hash below (a fresh timestamp with unchanged projects/services data is a no-op by design).

   First, run `python3 <skill-dir>/references/build-template.py`. With no arguments, the script:
   - Compares a content hash of the current `_system/cm-lookup-data.json` (projects + services only) against the hash recorded in the template's `.sha256` sidecar. If the lookup content is unchanged, it prints "Template up to date" and exits (fast — no work). Only an actual change to the projects/services data triggers a rebuild, so a no-op daily sync no longer forces one. A plugin update that changes the template's layout or formats (the script's `TEMPLATE_LAYOUT` number) also triggers one rebuild.
   - Otherwise it reads the JSON, rebuilds the four-sheet workbook (Draft Time Entries empty, FreshBooks Upload empty, Metadata column A pre-filled, Lookup Reference populated from the JSON, ServiceNames named range, Service dropdown on D2:D100), and writes to `_system/templates/timesheet-template.xlsx`.

   Then copy the canonical template to the working file path: `cp "<BartleBot folder>/_system/templates/timesheet-template.xlsx" "<BartleBot folder>/_references/timesheets/[filename].xlsx"`. Open the working file (the copy) with openpyxl. Subsequent fill-in steps modify the working file only — the canonical template stays untouched.

   If the build script errors, surface the exact error to the user. Common failures:
   - `Lookup file not found` — the sync workflow hasn't run yet, or file sync hasn't propagated the file. Tell the user to trigger the sync workflow manually.
   - `Lookup data has no projects` — the lookup spreadsheet's Projects tab is empty or the sync wrote a malformed file.

2. **Fill in Sheet 1 "Draft Time Entries"** — open the saved file with openpyxl. Append one row per time entry starting at row 2. Use the column order baked into the template (Date, Attorney, Project, Service, Hours, Description, Status, Confidence, Source). Write each Date as a date with no time of day (`datetime.date`, not `datetime.datetime`) and leave the cell's number format alone: the template formats column A as a date only (`mm/dd/yyyy`), so the column shows the date instead of `#####`. Mark each Status as `DRAFT`. The Service column has a dropdown wired to the `ServiceNames` named range — write the full service name (e.g. `09 - Communications with counsel and clients`) so the value is valid against the dropdown.

3. **Add the Total row** immediately below the last entry. In column D of that row write the string `TOTAL`. In column E of that row write the **formula string** `=SUM(E2:E<last_entry_row>)` (e.g. `=SUM(E2:E8)` if entries occupy rows 2 through 8). openpyxl stores values that start with `=` as formulas. The total MUST be a formula, never a pre-computed number — the reviewer must be able to edit any Hours cell and have the total recalculate.

4. **Do NOT fill Sheet 2 "FreshBooks Upload."** This sheet is **formula-driven** — every cell is a formula that derives from the matching Draft Time Entries row, so whatever the reviewer edits on the Draft sheet automatically flows into what actually gets posted. The template pre-bakes these formulas in rows 2-100; you fill only the Draft sheet and leave Sheet 2 alone. What the formulas produce:
   - `started_at` = the Draft Date rendered as `YYYY-MM-DDT09:00:00.000Z` (09:00 UTC keeps the entry on its intended calendar date in any U.S. time zone — never a bare date or a midnight value, both of which FreshBooks silently rejects or rolls to the prior day).
   - `duration` = Draft Hours x 3600 (seconds).
   - `project_id` / `client_id` = VLOOKUP of the Draft Project (FullName) against the Lookup Reference sheet.
   - `service_id` = VLOOKUP of the Draft Service against Lookup Reference.
   - `identity_id` = VLOOKUP of the Metadata `timekeeper_email` against the People block in Lookup Reference.
   - `note` = Draft Description; `is_logged` = TRUE. Rows self-blank when the Draft row is empty (including the bottom TOTAL row).

   Because the Project and Service columns on the Draft sheet are dropdowns wired to the lookup, an unmatched name cannot be typed — code non-billable or unmatched work to the firm's general project per Step 3 so `project_id` is never blank (a blank `project_id` is dropped by FreshBooks while the post still reports success).

   The template ships **sheet-protected**: the three derived sheets are fully locked, and the Draft sheet blocks row/column insert+delete while leaving the entry cells editable. openpyxl writes through protection (it is a UI-only lock), so the fill steps work normally; the protection only stops a human from structurally breaking the formulas in Excel.

5. **Fill in Sheet 3 "Metadata"** — column A is already pre-filled with the ten required machine-readable labels (`submitted_by`, `submitted_by_email`, `timekeeper`, `timekeeper_email`, `date_range_start`, `date_range_end`, `generated_at`, `entry_count`, `total_hours`, `mode`). DO NOT MODIFY column A. **B8 (entry_count) and B9 (total_hours) are pre-filled with formulas — leave those two cells untouched.** Fill in column B for the other rows:

   | Row | Column A (pre-filled, do not touch) | Column B (you fill in) |
   |-----|--------------------------------------|------------------------|
   | 1 | submitted_by | Full name of person who generated the sheet |
   | 2 | submitted_by_email | Email of submitter (from People data fetched in Step 1) |
   | 3 | timekeeper | Full name of attorney whose time is being logged |
   | 4 | timekeeper_email | Email of timekeeper (from People data) |
   | 5 | date_range_start | YYYY-MM-DD |
   | 6 | date_range_end | YYYY-MM-DD |
   | 7 | generated_at | ISO 8601 timestamp |
   | 8 | entry_count | **Do not write.** The template pre-fills B8 with `=COUNTA('Draft Time Entries'!A2:A100)` (auto-counts entries; the TOTAL row's blank Date excludes it). Leave B8 untouched. |
   | 9 | total_hours | **Do not write.** The template pre-fills B9 with `=ROUND(SUMIF('Draft Time Entries'!D2:D100,"<>TOTAL",'Draft Time Entries'!E2:E100),1)` (auto-sums Hours, excludes the bottom TOTAL row, rounds to 0.1 to avoid floating-point artifacts like 4.3999999999999995, recalculates on edit). Leave B9 untouched. |
   | 10 | mode | "timekeeper_writeup" or "assistant_summary" |

6. **Do NOT touch Sheet 4 "Lookup Reference."** It was populated by build-template.py from the lookup data (projects, services, and a People block with Email/PersonID used by the identity_id formula) and is correct as-is. If the user reports stale data (e.g., a new matter is missing), the fix is to confirm the matter is in the lookup spreadsheet, not to edit Sheet 4 inline.

7. **Bake the formula values (recalc).** The Upload sheet, the Metadata totals, and the Total row are formulas with no cached values until the workbook is calculated. After filling the Draft and Metadata sheets and saving with openpyxl, recalculate so the posting workflow (and any reader that does not evaluate formulas) sees real values:

   ```
   soffice --headless --calc --convert-to xlsx --outdir <tmpdir> "<workfile>"
   ```

   then move the recalculated file from `<tmpdir>` back over the working file (LibreOffice keeps the formulas AND writes their computed results). If `soffice` is unavailable, the formulas still resolve when the reviewer opens and saves the file in Excel during review — but run the recalc whenever possible so the file posts correctly even if uploaded without being opened in Excel first.

**Filename format:** `[Attorney_LastName]_TimeEntries_[StartDate]_to_[EndDate].xlsx`
Example: `Roe_TimeEntries_2026-04-07_to_2026-04-11.xlsx`

In Timekeeper Writeup mode, `submitted_by` and `timekeeper` are the same person. In Assistant Summary mode, `submitted_by` is the assistant and `timekeeper` is the attorney. The posting workflow sends its success/failure notification to the `submitted_by_email` address.

### Step 6: Present and Save

1. Present the draft spreadsheet to the user for review.
2. Explain any "Low" confidence entries and why they were flagged.
   - **Possible entries from received email only** (Step 3, item 6): give them in a separate table in the run summary, not on the sheet, with the date, the case, the sender and subject, the possible activity, and a suggested time. Ask which to add. Leave the section out when there are none.
3. Remind the user to:
   - Review all entries, especially flagged ones
   - Adjust hours as needed
   - **Edit only the Draft Time Entries sheet.** The FreshBooks Upload, Metadata, and Lookup Reference sheets are locked because they are formula-driven; the Draft sheet is the only one you edit. **Save the file in Excel before posting** so the formulas recalculate into the values that get posted.
   - **The Draft sheet is protected against inserting or deleting rows** (no password — Review > Unprotect Sheet if you ever truly need to), so a stray row-delete can't misalign the Upload formulas. Therefore: **to add an entry, type into the next empty row; to remove one, clear its cells** (select them and press Delete). Use the Project and Service **dropdowns** so values always resolve to FreshBooks IDs. Prefer clearing entries from the bottom up to avoid leaving a blank row in the middle.
4. State once, in the run summary, the standing coverage caveat: entries are derived from file writes, task completions, calendar and email, so work that produced none of those four is not on the sheet and must be added by hand. Do not restate it as a defect or a tooling flag, and do not record it in the tracking log as a recurring finding.
5. **Do not upload the file anywhere.** The skill never posts the file or triggers the posting workflow. The reviewer opens the workbook, makes any changes, saves, then posts it by the firm's submit path (`billing.submit_path`). The audit-trail copy at `_references/timesheets/[filename].xlsx` (written in Step 5) stays put.

   Do NOT state in the run summary that the file was not posted, and do not remind the reviewer to submit it. This is the standing process and needs no restatement.
6. Update the tracking log (see below).

### Weekly Consolidation

Triggers: "consolidate my timesheet," "combine same-day entries," or the "Weekly time consolidation" scheduled task. Only for a timekeeper whose rules name a master timesheet and a consolidation rule.

1. **Window.** From the last "Consolidated through" line in the tracking log to the end of yesterday.
2. **Work out the merges, reading only.** Group each matter's rows by day. Bracket-labeled entries the rules keep separate stay separate. For each group, the combined row has the summed hours (Claude's column is the sum of that column; the timekeeper's own hours column is the sum of their values, where a row with none adds its Claude hours) and the descriptions joined in time order.
3. **Ask and stop.** Report each proposed merge (date, matter, rows, combined hours, combined description), anything flagged instead of merged and why, and a daily-total check, and ask the timekeeper to reply in the session. Log "Consolidation proposed, awaiting <Initials>." Do not write the workbook. With nothing to merge, log "Consolidated through: <date>" with "no merges" and end quietly.
4. **When the timekeeper agrees,** re-read the rows (they may have changed), make the merges as the rules' write method says (the web editor when the file is open), never typing in formula columns, then log "Consolidated through: <date>" and report the totals check.

### Tracking Log for Deduplication

Maintain a tracking log at `_references/timesheets/tracking-log.md` (or create it if it doesn't exist). After each successful run, append an entry:

```
## [Attorney Name] — [Date Range]
- Generated: [timestamp]
- File: [filename]
- Entries: [count] entries, [total hours] hours
- Sources: [summary of what data was used]
- Last email processed: [timestamp of most recent email included]
- Last calendar event processed: [timestamp of most recent event included]
```

Do not add a "not posted" line to log entries; posting is the reviewer's step and is never part of the run.

On the next run, read this log to determine where to pick up. If the user requests a date range that overlaps with a previous run, warn them and ask whether to skip the overlap or regenerate.

---

## Reference Files

Read these files when the skill triggers:

- **`_system/timesheet-matching-rules.md`** (the firm's copy; falls back to the plugin's generic **`references/matching-rules.md`**) — Project Matching Rules, Subject-Matter Matching Cues, Service Code Inference Rules, case-group call conventions, Co-Counsel Name Expansion. Read every run for entry-categorization logic. The plugin copy holds only generic rules; matter-specific cues and co-counsel names belong in the firm's copy.
- **`references/time-entry-format.md`** — Description (note) formatting, duration rules, and the **FreshBooks JSON schema**, including the required `started_at` format (`YYYY-MM-DDT09:00:00.000Z`). Read every run before filling Sheet 2.
- **The lookup file** (`billing.lookup_file`, default `_system/cm-lookup-data.json`) — Live lookup data (projects, services, people), synced from the firm's lookup spreadsheet by the sync workflow.
- **`_system/templates/timesheet-template.xlsx`** — Canonical empty timesheet workbook. Refreshed from cm-lookup-data.json by `build-template.py` when stale; copied to the working file at the start of each timesheet run.
- **`references/build-template.py`** — Python script that refreshes `_system/templates/timesheet-template.xlsx` from cm-lookup-data.json. Invoked at the start of Step 5; self-skips when the template is already up to date.
- **`_references/timesheets/tracking-log.md`** — Append-only log of past runs. Created automatically on first run if it doesn't exist.
- **`_system/timesheet-rules-<Initials>.md`** — A timekeeper's standing rules, read first when it exists (template: **`references/timekeeper-rules-template.md`**).

The single source of truth for lookup data is the firm's lookup spreadsheet, which `/bartlebot:open-case` and any manual edits write into. The sync workflow copies it to the lookup file; this skill never fetches it over the network.

---

## Important Reminders

- The spreadsheet is a DRAFT. It exists so a human can review before anything hits FreshBooks. Never skip the review step.
- Duration estimates are educated guesses. The reviewer should always adjust based on their knowledge of the actual work performed.
- When in doubt about a project or service code, mark the entry as "Low" confidence and explain in the Source column.
- Never label an entry "UNMATCHED" or leave its project blank. If an email thread can't be matched to a specific billable matter, assign it to the firm's general project (`billing.general_project`) and mark it Low confidence so the reviewer can reassign it. A blank project_id is silently dropped by FreshBooks even though the post reports success.
- Group liberally. Courts prefer fewer, more substantive entries over many tiny ones. Consolidate all of a day's work on the same case into one entry whenever it shares a service code; split only for separate significant tasks that require different service codes.
- If the lookup file is missing or stale, do NOT silently fall back to bundled data or generate a workbook from scratch. Surface the error and ask the user to trigger the sync workflow manually.
