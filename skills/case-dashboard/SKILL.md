---
name: case-dashboard
description: Build and maintain a Case Dashboard — a private claude.ai artifact that shows every active case in the firm's BartleBot folder as a card grid with live Google Calendar and Todoist integration. MANDATORY TRIGGERS — build dashboard, case dashboard, dashboard, refresh dashboard, rebuild dashboard, firm dashboard, case overview dashboard, case tracker, cases dashboard. Use when first setting up the dashboard for a user, when rebuilding it from scratch, or when refreshing it from updated case files. Invoked by the /case-dashboard command.
---

# Case Dashboard Skill

## Overview

The Case Dashboard is a private claude.ai artifact, published with the `Artifact` tool, that renders every active case as a card with:

- Caption, court, phase, billing reference, and short dated "Next" bullets
- Drill-down modal with tabs for Overview, Tasks, Events, Judge, Clients, Co-Counsel, Experts, Defense, and Procedures
- "This Week" panels for calendar events and Todoist tasks across all cases

Live data comes through the page's `mcp` capability: the page calls the viewer's Google Calendar and Todoist connectors every time it opens. Only each case's **metadata** (caption, parties, judge, phase, next items, etc.) is baked into the HTML. The dashboard therefore shows today's events and tasks without regeneration; it needs a republish only when case metadata changes.

The artifact is private to the user until they share it from the page's Share menu. A shared viewer sees live data only from their own connectors.

## Relationship to the `/case-dashboard` Command

- `/case-dashboard` is the user-facing entry point. It walks through prerequisites, configuration discovery, inventory confirmation, and the final summary.
- This skill is the detailed build protocol. The command defers to this file for anything substantive.

## File Locations

- Template: `{plugin root}/skills/case-dashboard/dashboard-template.html` — Artifact page content with `{{PLACEHOLDER}}` tokens in place of firm-specific data.
- Live dashboard: a claude.ai artifact. Its URL is recorded in `_system/protocols.md` Section 11 as "Case Dashboard URL".
- Source copy: `_system/dashboard/case-dashboard_source_<YYYY-MM-DD>.html` — an exact copy of what is live. Every refresh starts from the newest source copy, and every successful publish replaces it.
- Firm configuration: `_system/protocols.md` Sections 11 (Calendar) and 12 (Todoist).

## Page Format — Read Before Editing the Template or a Source Copy

- The file is Artifact page content, NOT a full HTML document. It begins with `<title>` then `<style>`, and has no `<!doctype>`, `<html>`, `<head>`, or `<body>` tags. Do not add any; the Artifact tool wraps the page at publish time.
- It has TWO `<script>` blocks. The first is the CONNECTOR BRIDGE (`getMcp`, `_mcpRoute`, `_normalizeMcp`, `callMcp`). It obtains the connector client with `window.claude.use("mcp")` and routes the page's three calls to the Google Calendar connector (`list_events`) and the Todoist connector (`find-tasks`, `find-tasks-by-date`). Never edit the bridge.
- `GCAL_TOOL`, `TODOIST_FIND_TASKS`, and `TODOIST_FIND_BY_DATE` are internal route keys, not connector tool names. No connector UUID belongs anywhere in the page.
- Dates: calendar all-day values go through `parseGCalDate()` and Todoist due dates through `parseTaskDate()`. Never pass a date-only string (`YYYY-MM-DD` or `...T00:00:00Z`) straight to `new Date()` — it parses as UTC and shows the previous day in U.S. time zones. Do not remove or bypass either helper.
- Never introduce `window.cowork` or any Cowork artifact API. Those tools were retired on 10/7/2026.
- The popup's Status and Deadline notes render through `detailBulletsHtml()`; links are built by `obsidianHref()` from `OBSIDIAN_VAULT` (the `{{VAULT_NAME}}` token). Each link is a plain `<a href="obsidian://open?vault=…&file=…" target="_blank">` with no click handler. Users open them with claude.ai's "open links in default browser" option, which hands the link to Obsidian, so keep them plain anchors. Never edit `detailBulletsHtml`, `obsidianHref`, or `OBSIDIAN_VAULT`.
- The page keeps no browser storage and writes nothing. All changes flow from case files to the dashboard, never the reverse.

## Configuration Discovery

Before building the dashboard, the skill needs:

1. **Firm-wide deadlines calendar** — the Google Calendar that holds filing deadlines, SOL deadlines, and other case-wide dates.
2. **User's personal/scheduling calendar** — the Google Calendar that holds the user's hearings, depositions, meetings, and travel.
3. **Todoist project ID for each active case** — one Todoist project per case.
4. **Connector names** — the display names of the user's Google Calendar and Todoist connectors in the artifact `mcp` capability roster.

### Discovery Protocol

**Step A: Check `_system/protocols.md` first.**

If Section 11 has a deadlines calendar ID and a user calendar ID (not placeholder text like `{your-deadlines-calendar-id}`), use them. If Section 12 has a populated Todoist Project ID table, use it. Do not re-ask for values that are already recorded.

**Step B: Discover calendars only if needed.**

1. Call the Google Calendar `list_calendars` tool, resolving its name from the live tool list. Never copy a connector UUID from this document, a prior build, or a transcript.
2. Ask the user which calendar holds the firm's filing deadlines and which holds their personal hearings, depositions, and meetings.
3. Record both IDs in `_system/protocols.md` Section 11 with labels the user will recognize.

**Step C: Discover Todoist projects only if needed.**

1. Call the Todoist `find-projects` tool with no filter, resolving its name from the live tool list.
2. Match each active case folder by short name or caption, auto-map the obvious ones, and present the full mapping table.
3. Ask the user to confirm or correct it. Flag unmatched cases.
4. Write the confirmed mapping to protocols.md Section 12.

**Step D: Confirm the connector names.**

Load the `artifact-capabilities` skill and read its live connector roster. Record the exact display names of the Google Calendar and Todoist connectors (typically "Google Calendar" and "Todoist"). If either connector is missing from the roster, stop and tell the user which one to connect.

**PAUSE** after Steps B–D until the user confirms.

## Case Inventory

### Which folders to inventory

List every direct subfolder of `` whose name does NOT start with `_`. Skip `_inbox`, `_processed`, `_system`, `_templates`, `_closed`, `zz_closed` (closed cases, protocols §19), and any folder the user excludes. Folders that are not cases (for example, `AI Legal Librarian` or `Claude outputs`) are excluded too.

Also skip any folder that has no `00-master-summary.md` (not a case folder), and any folder whose `00-master-summary.md` first heading contains "EVALUATION ONLY" or "not engaged" (a matter under evaluation, not an active case). List skipped evaluation folders by name in the report so the user can add one deliberately once the firm is engaged.

### What to read per case

Always read:

- `00-master-summary.md` — the primary source for most dashboard fields
- `06-deadlines-and-tasks.md` — for `next_items` and `next_deadline` (the `## Upcoming Deadlines` table, cross-checked against the calendar)
- `03-witness-summaries.md` — for client and expert names, if the roles are tagged

Read if present:

- `08-contacts.md`, `defense-counsel.md`, or similar — for `defense_counsel` and `co_counsel`. Otherwise extract from 00 or recent correspondence.
- `court-procedures/` directory listing — filenames only, for the Procedures tab. Do not read their contents.

### Extraction schema (per case)

```js
{
  short_name: "Smith-v-Acme",           // folder name; canonical id
  caption: "Smith v. Acme Corp.",          // from 00
  billing_ref: "A01.261",                  // from 00, or "{verify}"
  court: "S.D. Tex.",                      // Bluebook-style abbreviation from 00
  case_no: "4:26-cv-01234",                // from 00, or "Not yet filed"
  phase: "Discovery",                      // from 00 "Phase" (short)
  phase_class: "discovery",                // one of: pleading, discovery, certification, dispositive, settlement, appeal, trial, prefiling
  posture: "Plaintiff",                    // from 00
  status_summary: [                        // popup "Status" bullets; see status/deadline-notes rules
    { text: "PA motion filed 9/4/26; unopposed", file: "Smith-v-Acme/docket/2026-09-04_motion-for-preliminary-approval/01_Motion-for-Preliminary-Approval.pdf", label: "PA motion" },
    { text: "Full case summary", file: "Smith-v-Acme/00-master-summary.md", label: "00 master summary" }
  ],
  next_items: [                            // card + popup "Next" bullets; see rules below
    { date: "2026-05-15", text: "Class cert motion due" },
    { date: null, text: "Answer was due May 1 — confirm filed" }
  ],
  next_deadline: [                         // popup "Deadline notes" bullets; see status/deadline-notes rules
    { text: "Joint CMS filed per 10/27 order — filing date {verify}" },
    { text: "Full deadlines table", file: "Smith-v-Acme/06-deadlines-and-tasks.md", label: "06 deadlines" }
  ],
  judge: { name: "Hon. Susan Illston", court: "N.D. Cal.", dept: null, notes: null },
  clients:   [{ name: "Jane Smith", role: "Named Plaintiff", contact: "..." }],
  co_counsel: [{ firm: "Firm X", attorneys: ["Jane Roe"], contact: "..." }],
  experts:   [{ name: "Dr. Smith", role: "Damages expert" }],
  defense_counsel: [{
    firm: "Defense Firm LLP", represents: "Acme Corp.",
    attorneys: ["Bob Jones"], address: "...", phone: "...", fax: "...", email: "...",
    source: "Answer, 2026-03-04"
  }],
  court_procedures_files: ["ND-Cal-civil-standing-order.pdf"],
  case_themes: ["..."],
  last_updated: "2026-10-14"               // date the entry was last patched
}
```

### `next_items` rules

- An array of `{ date: "YYYY-MM-DD" | null, text: "..." }` in chronological order, 2–6 items per case.
- Only the deadlines, hearings, and filings that matter most next.
- Each `text` is a short phrase, about 60 characters or fewer, that leads with what happens: "Joint CMS due", "PA hearing, 2:00 p.m.", "Serve Acme (Rule 4(m))". Give the time for hearings.
- No calendar event IDs, file paths, rule analysis, sources, or narrative. That detail stays in the case files, reached through the links in `status_summary` and `next_deadline`.
- A short `{verify …}` tag is allowed only when the date itself is in doubt.
- Use `date: null` for an action item with no fixed date ("No trial setting", "Answer was due Oct. 12 — confirm filed"). Remove it once resolved.
- The page renders the date ("Oct 19"; the year is added when it is not the current year) and hides any dated item once its date passes. When a passed deadline still needs follow-up, replace it with an undated "confirm" item.
- Every date must be traceable to `next_deadline`, the case file, or the calendar. Never edit `nextItemsHtml(c)`, and never put the long text back on the card.

### `status_summary` and `next_deadline` rules

- Each is an array of `{ text, file?, label? }`, 3–6 items, rendered as bullets in the popup's Status and Deadline notes, matching the Next field.
- Each `text` is one line, about 80 characters or fewer. Status says where the case stands. Deadline notes carry what the Next bullets can't: open {verify}/{confirm} flags, conflicts, and items with no fixed date.
- No calendar event IDs, rule computations, source chains, or narrative in `text`. That detail lives in the case files; link to it instead. Never paste long text back into either field.
- `file` is a path from the BartleBot folder (the vault root), forward slashes, spaces as-is, to an existing `.md` note or `.pdf` in the case folder. The page builds the `obsidian://` URL. No links into `_system/` or `drafts/`, and none to `.msg` or `.docx` files. `label` is short link text (defaults to the file name without `.md`).
- The last Status item is always `{ text: "Full case summary", file: "<Case>/00-master-summary.md", label: "00 master summary" }`; the last Deadline notes item is always `{ text: "Full deadlines table", file: "<Case>/06-deadlines-and-tasks.md", label: "06 deadlines" }`. Link the controlling order, brief, or letter where a bullet rests on one.
- A plain string in either field still renders (legacy), but never write one.

### `{verify}` discipline

If any field cannot be extracted from the case files, use `{verify}` (not an empty string, not a guess). Collect every `{verify}` flag and present them in the final summary. **A placeholder is 100x better than an invented fact.**

## Template Substitution

Load `dashboard-template.html` from this skill's folder and replace all ten tokens. Leaving any `{{...}}` in the final page is a build failure.

### Text tokens

- **`{{DASHBOARD_TITLE}}`** (in `<title>` and `<h1>`) — default `Case Dashboard`.
- **`{{FIRM_NAME}}`** (sub-header and Co-Counsel tab copy) — plain text, e.g., `Smith & Jones LLP`; a bare `&` renders correctly in both places.
- **`{{VAULT_NAME}}`** (footer, Obsidian links, court-procedures path) — `vault.name` from `_system/firm-settings.md`, the BartleBot folder's name (default `BartleBot`).
- **`{{USER_CAL_LABEL}}`** (footer, event source tags, comments) — the user's initials, e.g., `JQR`. Display-only; the CSS class key is the literal `User`.

### Connector tokens

- **`{{GCAL_SERVER}}`** and **`{{TODOIST_SERVER}}`** — the connector display names confirmed in Discovery Step D. They must match the server names in the `mcp` capability declaration exactly.

### Data tokens

- **`{{CALENDARS_CONFIG}}`** — two lines:
  ```js
  const DEADLINES_CAL = "<deadlines calendar id>";
  const USER_CAL = "<user calendar id>";
  ```
- **`{{CASES_ARRAY}}`** — `const CASES = [ ... ];` with one object per case per the schema, 2-space indentation, sorted alphabetically by `short_name`.
- **`{{CASE_TAGS}}`** — an ARRAY of `{ short, patterns }` objects used to match calendar events to cases:
  ```js
  const CASE_TAGS = [
    { short: "Roe-v-Widget",     patterns: [/widget/i, /\broe\b/i] },
    { short: "Smith-v-Acme",     patterns: [/\bacme\b/i, /smith/i] }
  ];
  ```
  Derive patterns from the short name, the caption's distinctive words, and the calendar nickname in protocols.md Section 11. Use word boundaries for short or common words.
- **`{{CASE_TODOIST_MAP}}`** — `const CASE_TODOIST_MAP = { "Smith-v-Acme": "<project id>", ... };`

### Validation before publishing

Work on a copy in the outputs directory named `case-dashboard.html`, then:

1. Confirm zero occurrences of `{{`.
2. Extract ALL `<script>` blocks, join them, and run `node --check`.
3. Evaluate the `const CASES = [ ... ];` array with `new Function(... + '; return CASES;')`; confirm the entry count equals the confirmed inventory and the `short_name:` count matches.
4. Confirm every case has a `next_items` array whose entries each have a `date` (YYYY-MM-DD or null) and a non-empty `text`, and that `status_summary` and `next_deadline` are each non-empty arrays whose entries have a non-empty `text`; confirm every `file` exists under the BartleBot folder (`test -f` with device_bash).
5. Confirm zero occurrences of `cowork` and of `mcp__` (no connector UUIDs).
6. Confirm the file starts with `<title>` and contains no `<!doctype>`, `<html>`, `<head>`, or `<body>` tag.
7. Confirm `function parseTaskDate` and `function parseGCalDate` are present and that no `new Date(` call takes a `dueDate` argument directly.

If any check fails, fix it before publishing.

## Publishing

Load the `artifact-capabilities` skill before the first publish (it governs the `capabilities` declaration). Then call the `Artifact` tool:

- **First build:** `action: "publish"`, `file_path` = the outputs copy, `icon: "calendar"`, a one-sentence `description` ("Live case overview with Google Calendar and Todoist integration."), and
  ```json
  "capabilities": { "mcp": { "servers": [
    { "server": "<GCAL_SERVER>",    "tools": ["list_events"] },
    { "server": "<TODOIST_SERVER>", "tools": ["find-tasks", "find-tasks-by-date"] }
  ] } }
  ```
  Record the returned URL in protocols.md Section 11 as "Case Dashboard URL".
- **Rebuild or refresh of an existing dashboard:** pass `url` = the recorded Case Dashboard URL, `file_path`, and a short `label` naming the cases changed. OMIT `capabilities` and `icon` so the stored declaration and icon carry forward. If the publish is refused because the artifact changed since your copy, read the live version (`action: "read"`), re-apply the changes to it, and publish again.
- **After every successful publish:** copy the published file to `_system/dashboard/case-dashboard_source_<today>.html` and delete the previous source copy. If `rm` fails with "Operation not permitted", request delete permission for the folder first. The source copy must always match what is live.
- **If the publish fails or the `Artifact` tool is unavailable:** do not replace or delete the existing source copy. Save the patched file as `_system/dashboard/case-dashboard_PENDING-PUSH_<today>.html` and say so at the top of the report.
- After publishing, say in one sentence what changed. Do not paste the URL unless the user asks.

## Incremental Weekly Refresh (Opt-In)

If the user opts into a weekly refresh, create a scheduled task:

- Tool: the session's scheduled-task creation tool (resolve from the live tool list)
- Name: `refresh-case-dashboard`
- Cron: `0 7 * * 1` (Mondays, 7:00 a.m. local)
- Prompt: the **Incremental Refresh Prompt** below, with the dashboard URL, calendar IDs, and BartleBot folder path filled in. A scheduled run cannot ask the user questions, so the prompt must carry those values rather than deferring to protocols.md for them.

### Incremental Refresh Prompt

```
INCREMENTAL weekly refresh of the Case Dashboard, a claude.ai artifact at
<Case Dashboard URL>, plus a calendar-versus-case-file audit. Patch only what
has changed; do NOT rebuild the CASES array. Load the bartlebot:case-dashboard
skill and follow its Page Format, next_items rules, Validation, and Publishing
sections.

1. CALENDAR PASS — FIRST, before reading any case file. Pull all events from
   the Deadlines calendar (<id>) and the user calendar (<id>) for the next 120
   days (list_events, orderBy startTime, pageSize 100); extend past 120 days for
   any case whose files reference a later setting. Also pull the 14 days BEFORE
   today on the Deadlines calendar to catch deadlines that passed since the last
   run. Match events to cases with CASE_TAGS and tabulate every hearing, filing
   deadline, and status conference, with the source each description cites.

2. Load the newest _system/dashboard/case-dashboard_source_*.html, copy it to
   the outputs directory as case-dashboard.html, and parse the CASES array.
   If no source copy exists, read the live page with the Artifact tool and save it
   as the source copy first.

3. Inventory the BartleBot folder — every direct subfolder not starting with "_",
   excluding zz_closed/. Skip any folder with no 00-master-summary.md (not a
   case) and any folder whose 00-master-summary.md first heading says
   "EVALUATION ONLY" or "not engaged"; list skipped evaluation folders in the
   report.

4. For each case, read 00-master-summary.md and 06-deadlines-and-tasks.md and
   diff against BOTH the CASES array and the calendar table. Do NOT use file
   modification times or Update Log entries to decide which cases to open; read
   the actual deadlines table. Check docket/ for filings newer than the case
   file's last entry, and _inbox for a current hearings schedule.

5. RECONCILE, in both directions:
   - Calendar ahead of the case file on a DATE, TIME, or SETTING: the calendar
     controls. Correct the case file (strike the superseded row, add the new row
     with its source, log it with the calendar event ID).
   - Case file ahead of the calendar: propose a calendar correction for the
     user's confirmation. NEVER write to the calendar.
   - An order in docket/ contradicts the calendar: surface both and wait.
   - A deadline missing from the calendar may have been deleted on purpose:
     report it; do not recreate it.
   - Case file substantively newer than the dashboard (phase, posture, counsel,
     experts): update the dashboard entry.
   - Any changed date and any deadline that passed since the last run: update
     next_items per the skill's next_items rules, and status_summary and next_deadline per its status/deadline-notes rules (short bullets with Obsidian links; never long text).

6. New case folder: add an entry with next_items, status_summary, and next_deadline ({verify}
   anything the files don't supply). Folder gone or moved to zz_closed: remove the
   entry. A new active case with no Todoist mapping: add it with an empty
   Todoist mapping (the card shows "no project mapped"), publish everything
   else, and ask in the report which project to map. Never hold the whole
   publish for one unmapped case.

7. Patch the copy with minimum footprint, scoped to each case's block. Never
   touch markup, CSS, the connector bridge, nextItemsHtml or other render
   functions, CASE_TAGS, or CASE_TODOIST_MAP unless the task requires it. Run
   the skill's Validation checks, then publish and refresh the source copy per
   its Publishing section.

8. If nothing changed in either direction, report "No changes this week" and
   STOP without publishing. Passed dated items hide on their own; a passed
   deadline alone is not a reason to republish unless it needs a "confirm" item.

REPORT: calendar-ahead corrections made to case files; proposed calendar
corrections (never executed); deadlines on the calendar with no case-file
counterpart and the reverse; deadlines passed with no recorded disposition;
dashboard patches, with each patched case's new next_items; publish and
source-copy confirmation (or PENDING-PUSH); every {verify} flag raised or
carried forward.
```

## Quality Standards

### Completeness

- Every active case folder appears on the dashboard unless explicitly excluded.
- Every case has at minimum: caption, court, judge, phase, posture, status_summary, next_items, next_deadline.
- Every Todoist-mapped case shows tasks; unmapped cases show a "no project mapped" note.
- Every case has at least one `CASE_TAGS` pattern.

### Accuracy

- No invented data. Use `{verify}` whenever a field is missing.
- Judge names in full honorific form ("Hon. Susan Illston").
- Court names in Bluebook-style abbreviation ("N.D. Cal.").
- The calendar is the system of record for dates, times, and settings. Where a case file and the calendar disagree on a date, the calendar controls and the case file is corrected — unless an order in `docket/` contradicts the calendar, which is surfaced to the user rather than resolved by rule.
- A calendar entry is not a primary source. Adopt its date; do not treat it as documented until the underlying order is filed in `docket/`.
- Never write to the calendar during a build or refresh. Propose corrections and wait.

### Usability

- CASES sorted alphabetically by `short_name`.
- `phase_class` drawn from the fixed list above so the badge colors stay consistent.
- CASE_TAGS patterns specific enough to avoid cross-matching ("Smith" alone is too broad).

## Integration Notes

- This skill assumes `/setup` has created `_system/protocols.md`. If it is missing, stop and direct the user to `/setup`.
- For firms with multiple attorneys, each attorney builds a dashboard from their own account, using the firm deadlines calendar plus their personal calendar. The CASES metadata is the same for everyone.
- The dashboard is read-only. It does not modify case files, Todoist tasks, or calendar events.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Panels say live data needs connector access | Page opened outside claude.ai, viewer not signed in, or connectors not allowed for the page | Open on claude.ai while signed in and allow Google Calendar and Todoist when prompted |
| Calendar or Todoist fails after working before | Connector renamed, disconnected, or reconnected under a different name | Check the `artifact-capabilities` roster; if the name changed, update `GCAL_SERVER`/`TODOIST_SERVER` in the page and republish with a matching `capabilities` declaration |
| Card shows no events though events exist | CASE_TAGS pattern too narrow | Add patterns for that case's calendar nickname |
| Card shows no tasks though Todoist has tasks | CASE_TODOIST_MAP missing or wrong project ID | Check protocols.md Section 12 |
| Refresh reintroduces stale data | Source copy drifted from the live page (a publish without a source-copy update) | Read the live page with the Artifact tool, rebuild the source copy from it, then re-apply the changes |
| Publish refused | The artifact changed since your copy | Read the live version, re-apply the changes, publish again |
| All-day event shows one day early | The connector returns all-day dates as UTC-midnight ISO strings | Keep the template's `parseGCalDate` helper when editing |
| Obsidian link does nothing | Browser blocked the custom-scheme link, or Obsidian not running | Use claude.ai's "open links in default browser" option; confirm the Obsidian vault name matches `vault.name` in firm settings |
