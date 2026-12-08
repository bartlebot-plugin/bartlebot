---
name: case-dashboard
description: Build and maintain a Case Dashboard — a private claude.ai artifact that shows every active case in the firm's BartleBot folder as a card grid with live Google Calendar or Outlook Calendar integration and, for Todoist firms, live Todoist tasks (Task List firms get a link to the task list). MANDATORY TRIGGERS — build dashboard, case dashboard, dashboard, refresh dashboard, rebuild dashboard, firm dashboard, case overview dashboard, case tracker, cases dashboard. Use when first setting up the dashboard for a user, when rebuilding it from scratch, or when refreshing it from updated case files. Invoked by the /case-dashboard command.
argument-hint: '<optional: leave blank for interactive setup, or pass "refresh" to skip questions and use existing config>'
---

# Case Dashboard Skill

## Running This Skill

This skill builds a Case Dashboard as a private claude.ai artifact. The page fetches calendar events (Google Calendar, or Outlook through the Microsoft 365 connector — `calendars.provider`) (and, when `tasks.app` is `todoist`, Todoist tasks) live through its `mcp` capability every time it opens; for a Task List firm the tasks live in the dashboard's own database and its task panels show and edit them, and with no task app they say so. It displays a card grid of every active case, each with short dated "Next" bullets read live from the calendar each time the page opens (the case file's `next_items` are the fallback and supply undated items and dates beyond the 120-day calendar window) and drill-down tabs (Overview, Tasks, Events, Judge, Clients, Co-Counsel, Experts, Opposing Counsel, Procedures).

Invocation: `/bartlebot:case-dashboard <instructions>`. The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

The steps below are the entry procedure. The sections after them hold the build protocol, the page format, the template, the extraction schema, and the publishing steps; read the section a step names before doing that step.

---

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, one person owns the dashboard page (the person who first published it): only the owner builds it, changes its template, and shares it (Can edit for case managers, Contributor for everyone else). Case data lives in the page's database, and each manager's `/manage-cases` run updates the entries for their own cases (case-dashboard skill, "Shared Data"); the firm-wide manager's run keeps everyone's followed-case lists current. A manager who runs this command refreshes only their own cases' entries; anyone else is told who owns the dashboard.

## Step 1: Prerequisites Check

Confirm that the BartleBot folder exists and has a `_system/` subfolder. If not, tell the user to run `/setup` first and stop.

Check whether a dashboard already exists:

1. Look for "Case Dashboard URL" in `_system/protocols.md` Section 11, and for a source copy in `_system/dashboard/`.
2. If neither is recorded, call the `Artifact` tool with `action: "list"` and look for an artifact titled "Case Dashboard".
3. If one exists, ask the user: *rebuild from scratch* or *refresh* (diff-only update)? For a refresh, follow this skill's Incremental Refresh Prompt instead. A rebuild republishes to the SAME URL so the link the user already has keeps working.

## Step 2: Discover Configuration

Follow this skill's **Configuration Discovery** section:

1. Calendars — use Section 11 if populated; otherwise, for Google, call the Google Calendar `list_calendars` tool (resolve its name from the live tool list), or for Outlook ask for the calendar names, and ask which calendar holds firm deadlines and which holds the user's hearings and meetings.
2. Task app — read `tasks.app` from `_system/firm-settings.md` (for `tasklist`, `tasks.page_url` is this dashboard's own URL, or empty before its first publish). Todoist firms only: use Section 12 if populated; otherwise call `find-projects` and confirm the case-to-project mapping with the user.
3. Connectors — load the `artifact-capabilities` skill and confirm the display name of the calendar connector (Google Calendar or Microsoft 365), and of the Todoist connector for Todoist firms. If a needed connector is missing, stop and tell the user which to connect.
4. Record any newly discovered values in `_system/protocols.md`.

## Step 3: Inventory Active Cases

List every direct subfolder of the BartleBot folder that does NOT start with `_`. For each case, read:

- `00-master-summary.md` — caption, court, judge, phase, posture, status
- `06-deadlines-and-tasks.md` — upcoming deadlines, for `next_items` (short bullets) and `next_deadline` (full detail)
- `03-witness-summaries.md` — client and expert identities, if present
- `08-contacts.md` or any opposing-counsel, defense-counsel, or co-counsel file; otherwise 00 or correspondence
- The `court-procedures/` directory listing

Extract per this skill's schema and `next_items` rules. Flag anything unverifiable with `{verify}` — a placeholder is 100x better than an invented fact.

## Step 4: Present Inventory for Confirmation

Show a compact table of the cases found, with each case's phase and `next_items` bullets. Ask the user to confirm and to name any case to exclude. **PAUSE** for confirmation.

## Step 5: Assemble the Page

Load `dashboard-template.html` from this skill's folder and replace all twelve tokens as Template Substitution below describes: `{{DASHBOARD_TITLE}}`, `{{FIRM_NAME}}`, `{{VAULT_NAME}}`, `{{USER_CAL_LABEL}}`, `{{CAL_PROVIDER}}`, `{{GCAL_SERVER}}`, `{{TODOIST_SERVER}}`, `{{TASK_APP}}`, `{{CALENDARS_CONFIG}}`, `{{CASES_ARRAY}}`, `{{CASE_TAGS}}`, `{{CASE_TODOIST_MAP}}`. Save the result in the outputs directory as `case-dashboard.html` and run this skill's Validation checks.

## Step 6: Publish

Follow this skill's **Publishing** section: first build with `icon` and the `mcp` `capabilities` declaration (the Todoist server only for Todoist firms); rebuilds to the recorded URL with `capabilities` and `icon` omitted, unless the task app changed to or from Todoist, which needs the full declaration again. After a successful publish, save the source copy to `_system/dashboard/` and record the URL in protocols.md Section 11.

## Step 7: Offer Weekly Refresh (Opt-In)

Ask: *Do you want the dashboard refreshed weekly from your case files and calendar?* Default yes. If yes, write the `refresh-case-dashboard` prompt as Incremental Weekly Refresh below describes (dashboard URL and calendar IDs filled in), save it to `_system/scheduled-task-prompts/`, and walk the user through creating the task in the desktop app (setup Step 10); Claude does not create it. If no, tell the user they can ask Claude to "refresh the dashboard" at any time.

## Step 8: Final Summary

Report:

- Whether the dashboard was created or updated (the card in the app links to it; do not paste the URL unless asked)
- Number of cases on the dashboard
- Which calendars are wired in (names, not raw IDs), and how tasks appear (live Todoist, the dashboard's own task list, or none)
- Whether the weekly refresh is enabled and when it next runs
- Every `{verify}` flag needing attention
- That the dashboard is private until the user shares it from the page's Share menu

## Important Notes

- Trust the protocols file. If `_system/protocols.md` has calendar IDs and (for Todoist firms) Todoist project IDs, use them — do not re-ask.
- Never invent metadata. If a field is not in the case files, use `{verify}`.
- The template is about 1,300 lines. Read and assemble it in chunks, or delegate assembly to a subagent if the context is getting full.
- The page is Artifact page content, not a full HTML document. Never add `<!doctype>`, `<html>`, `<head>`, or `<body>` tags, never edit the connector bridge, and never reintroduce `window.cowork`.

---

## Overview

The Case Dashboard is a private claude.ai artifact, published with the `Artifact` tool, that renders every active case as a card with:

- Caption, court, phase, billing reference, and short dated "Next" bullets
- Drill-down modal with tabs for Overview, Tasks, Events, Judge, Clients, Co-Counsel, Experts, Opposing Counsel, and Procedures
- "This Week" panels for calendar events and tasks across all cases (live Todoist tasks when `tasks.app` is `todoist`; the built-in Task List's tasks, kept in the dashboard's own database, when it is `tasklist`; a "No task app" note when it is `none`)

Live data comes through the page's `mcp` capability: the page calls the viewer's calendar connector (Google Calendar, or the Microsoft 365 connector for Outlook — `calendars.provider` in firm settings), and the Todoist connector when `tasks.app` is `todoist`, every time it opens. For a Task List firm (`tasklist`) the dashboard IS the task list: tasks are documents in the page's own database (collection `tasks`, written by Claude through the task-list skill and by people on the page), shown live in This Week, See all tasks, the Overview tab's Next tasks, and the Tasks tab, where people with Contributor access or higher can add, edit, complete, and reschedule tasks, and show or hide subtasks with the arrows (subtasks start hidden; the arrow beside a parent task shows them). There is no separate Task List page. Each case's **metadata** (caption, parties, judge, phase, next items, etc.) lives in the page's database, one entry per case ("Shared Data" below); a snapshot is also baked into the HTML as the fallback when the database cannot be reached. Updating a case means writing its database entry, not republishing the page; the page is republished only when the template changes.

Each viewer sees the cases they follow (team mode), can pin or hide cases privately, and can switch on "Show all cases." Each viewer can also set a **Folder location** (the full path to the case folder on their own computer, saved with their personal settings); **Copy path** buttons then copy a full local path that pastes into File Explorer's address bar. The page cannot know where the folder is on each computer, and browsers block links from claude.ai to local files, so there is no clickable file link.

The artifact is private to the user until they share it from the page's Share menu. A shared viewer sees live data only from their own connectors.

## File Locations

- Template: `dashboard-template.html` in this skill's base directory — Artifact page content with `{{PLACEHOLDER}}` tokens in place of firm-specific data.
- Live dashboard: a claude.ai artifact. Its URL is recorded in `_system/protocols.md` Section 11 as "Case Dashboard URL".
- Source copy: `_system/dashboard/case-dashboard_source_<YYYY-MM-DD>.html` — an exact copy of what is live. Every refresh starts from the newest source copy, and every successful publish replaces it.
- Firm configuration: `_system/protocols.md` Sections 11 (Calendar) and 12 (Tasks), and `tasks.app` / `tasks.page_url` in `_system/firm-settings.md` (for a Task List firm, `tasks.page_url` is this dashboard's URL).

## Page Format — Read Before Editing the Template or a Source Copy

- The file is Artifact page content, NOT a full HTML document. It begins with `<title>` then `<style>`, and has no `<!doctype>`, `<html>`, `<head>`, or `<body>` tags. Do not add any; the Artifact tool wraps the page at publish time.
- Right after `</style>` it has one JSON tag, `<script type="application/json" id="claude-artifacts-manifest">{"permissions": ["notifications"]}</script>`. It is not JavaScript: it names the one desktop-app permission the page uses (task reminders, below). Keep it exactly as it is, once.
- It has TWO JavaScript `<script>` blocks (plain `<script>` tags). The first is the CONNECTOR BRIDGE (`getMcp`, `_mcpRoute`, `_normalizeMcp`, `callMcp`). It obtains the connector client with `window.claude.use("mcp")` and routes the page's three calls to the calendar connector (Google Calendar `list_events`, or Microsoft 365 `outlook_calendar_search` when `CAL_PROVIDER` is `outlook`) and the Todoist connector (`find-tasks`, `find-tasks-by-date`). Never edit the bridge except to fill its tokens.
- The task panels are gated by `TASK_APP` (the `{{TASK_APP}}` token, read once near the top of the second script). Only `"todoist"` calls Todoist. `"tasklist"` (`DASH_TASKS`) draws every task panel (This Week, the Tasks page, the Overview tab's Next tasks, the Tasks tab) from the page's `tasks` collection through the DASHBOARD TASKS block (`dtStart`, `dtRenderWeek`, `dtRenderCaseTab`, `dtNextHtml`, `dtRenderView`), never calls Todoist, and keeps its add forms outside the parts redrawn on each database update. A task's Edit form opens only in the view where Edit was clicked (`dtEditScope`), and a redraw while it is open keeps what the user has typed. `"none"` renders `taskNoteHtml()`. An unrecognized or unfilled value means `"todoist"`. Keep the gate on every task caller; the bridge itself stays untouched.
- **The Tasks page (Task List firms only).** `dtStart` shows the Overview / Tasks tabs (`#page-tabs`, hidden for every other task app); the Tasks tab swaps `#overview-view` for `#tasks-view`, and "See all tasks" opens it at All open. The page has the built-in views (Today with a seven-day strip, Next 7 days, My tasks, All open), a view per case, and saved views; `dtViewTasks` picks the tasks and `dtViewBodyHtml` draws them. The rules it must keep, all stated in the task-list skill:
  - *Start dates.* `dtOnDay` decides what a day's list shows: tasks in progress that day (`start` through `due`), tasks due that day, and, on today only, overdue tasks. `dtInWeek` adds tasks in progress or starting within seven days to the This Week card. A quick reschedule moves `start` with `due`.
  - *Repeating tasks.* The next occurrence is written only in the check-off handler (`dtNextDoc`, id `<series>--<YYYYMMDD>`), and only if no document with that id exists. Nothing creates tasks on a timer or on load.
  - *Saved views.* Private views live in the viewer's settings (`taskViews`); shared views in the `task_views` collection. The view editor (`#tv-editor`), the add form (`#tv-add`), and the initials form (`#tv-me`) sit outside the parts redrawn on each database update.
  - *People.* `dtLoadPeople` reads `meta/people` once for the assignee pick list and the viewer's own initials; a viewer it cannot match enters initials on the page (`initials` in their settings).
  - *Reminders.* `dtDeskStart` asks for the `desktop` capability. In the installed desktop app, with the notifications permission granted, `dtRemindTick` (each minute) shows one notification per task and date, to the assignee, once per computer per day. The permission is requested only from the "Turn on reminders" button, never on load. Outside the app the page offers Install as app, or says nothing. The page asks for no other desktop permission and never touches files or runs commands.
- The This Week – To-Dos card shows at most three top-level rows (`DT_WEEK_CAP`), ordered by priority (P1 first), then earliest due date, then title (`dtCmpPri` for the Task List; the same order in `renderWeekTodoist()` for Todoist). On a Task List firm the card lists tasks due within seven days or overdue and tasks in progress or starting within seven days. When more tasks qualify than the card shows, the card ends with a "Show all N" button (`dt-week-more`, state `dtWeekAll`) that expands the card in place and a "Show fewer" button that collapses it; N and the count bubble in the card header are the full number. Subtasks under an expanded parent keep date order, and every other task view (the case Tasks tab, See all tasks, Next tasks) keeps `dtCmp`. The This Week – Calendar card and a case's Next tasks list have no such cap. The two card titles use an en dash with a space on each side.
- Card Next bullets: `nextItemsHtml()` shows calendar events once `loadLiveNext()` has read the 120-day window (title-only matching, `LIVE_NEXT_SKIP`, `LIVE_NEXT_MAX`); until then, and if the calendar fails, it shows `staticNextItemsHtml()`. Keep the start-up call and the call after each `cases` snapshot.
- `GCAL_TOOL`, `TODOIST_FIND_TASKS`, and `TODOIST_FIND_BY_DATE` are internal route keys, not connector tool names. No connector UUID belongs anywhere in the page.
- Dates: calendar all-day values go through `parseGCalDate()` and Todoist due dates through `parseTaskDate()`. Never pass a date-only string (`YYYY-MM-DD` or `...T00:00:00Z`) straight to `new Date()` — it parses as UTC and shows the previous day in U.S. time zones. Do not remove or bypass either helper.
- Never introduce `window.cowork` or any Cowork artifact API. Those tools were retired on 10/7/2026.
- The popup's Status and Deadline notes render through `detailBulletsHtml()`; links are built by `obsidianHref()` from `OBSIDIAN_VAULT` (the `{{VAULT_NAME}}` token). Each link is a plain `<a href="obsidian://open?vault=…&file=…" target="_blank">` with no click handler. Users open them with claude.ai's "open links in default browser" option, which hands the link to Obsidian, so keep them plain anchors. Never edit `detailBulletsHtml`, `obsidianHref`, or `OBSIDIAN_VAULT`.
- The page writes only the viewer's own settings (pin/hide/show-all, Folder location `localRoot`, initials, and private saved task views; `data/users/<id>/dashboard`, with browser storage as a fallback) and, on a Task List firm, tasks and shared saved views (`tasks`, `task_views`). Case data flows from case files to the dashboard, never the reverse. Never edit the SHARED DATA AND PERSONAL VIEW block, `isCaseShown`, or `startSharedView` except to fix them in the template.

## Configuration Discovery

Before building the dashboard, the skill needs:

1. **Firm-wide deadlines calendar** — the calendar that holds filing deadlines, SOL deadlines, and other case-wide dates.
2. **User's personal/scheduling calendar** — the calendar that holds the user's hearings, depositions, meetings, and travel.
3. **Task app** — `tasks.app` in `_system/firm-settings.md` (`todoist`, `tasklist`, or `none`; missing means `todoist`), and for `tasklist` its `tasks.page_url` (empty until this dashboard is first published; then the dashboard's URL).
4. **Todoist project ID for each active case** — Todoist firms only; one Todoist project per case.
5. **Connector names** — the display names of the user's calendar connector (Google Calendar or Microsoft 365), and for Todoist firms the Todoist connector, in the artifact `mcp` capability roster.

### Discovery Protocol

**Step A: Check `_system/protocols.md` first.**

Read `calendars.provider` from firm settings (`google` or `outlook`). If Section 11 has a deadlines calendar ID (Outlook: calendar name) and a user calendar ID (not placeholder text like `{your-deadlines-calendar-id}`), use them. Read `tasks.app` from firm settings. For Todoist firms, if Section 12 has a populated Todoist Project ID table, use it. Do not re-ask for values that are already recorded.

**Step B: Discover calendars only if needed.**

1. Google: call the Google Calendar `list_calendars` tool, resolving its name from the live tool list. Outlook: ask the user for the calendar names (the Microsoft 365 connector finds calendars by name; the user's own default calendar needs no name). Never copy a connector UUID from this document, a prior build, or a transcript.
2. Ask the user which calendar holds the firm's filing deadlines and which holds their personal hearings, depositions, and meetings.
3. Record both IDs (Outlook: names) in `_system/protocols.md` Section 11 with labels the user will recognize.

**Step C: Discover Todoist projects only if needed (Todoist firms only; skip for `tasklist` and `none`).**

1. Call the Todoist `find-projects` tool with no filter, resolving its name from the live tool list.
2. Match each active case folder by short name or caption, auto-map the obvious ones, and present the full mapping table.
3. Ask the user to confirm or correct it. Flag unmatched cases.
4. Write the confirmed mapping to protocols.md Section 12.

**Step D: Confirm the connector names.**

Load the `artifact-capabilities` skill and read its live connector roster. Record the exact display names of the calendar connector (typically "Google Calendar", or "Microsoft 365" for Outlook) and, for Todoist firms only, the Todoist connector (typically "Todoist"). If a needed connector is missing from the roster, stop and tell the user which one to connect. Task List and no-task-app firms do not need Todoist.

**PAUSE** after Steps B–D until the user confirms.

## Case Inventory

### Which folders to inventory

List every direct subfolder of the BartleBot folder whose name does NOT start with `_`. Skip `_inbox`, `_processed`, `_system`, `_templates`, `_closed`, `zz_closed` (closed cases, protocols §19), and any folder the user excludes. Folders that are not cases (for example, `AI Legal Librarian` or `Claude outputs`) are excluded too.

Also skip any folder that has no `00-master-summary.md` (not a case folder), and any folder whose `00-master-summary.md` first heading contains "EVALUATION ONLY" or "not engaged" (a matter under evaluation, not an active case). List skipped evaluation folders by name in the report so the user can add one deliberately once the firm is engaged.

### What to read per case

Always read:

- `00-master-summary.md` — the primary source for most dashboard fields
- `06-deadlines-and-tasks.md` — for `next_items` and `next_deadline` (the `## Upcoming Deadlines` table, cross-checked against the calendar)
- `03-witness-summaries.md` — for client and expert names, if the roles are tagged

Read if present:

- `08-contacts.md`, `opposing-counsel.md`, `defense-counsel.md`, or similar — for `opposing_counsel` and `co_counsel`. Otherwise extract from 00 or recent correspondence.
- `court-procedures/` directory listing — filenames only, for the Procedures tab. Do not read their contents.

### Extraction schema (per case)

```js
{
  short_name: "Smith-v-Acme",           // folder name; canonical id
  caption: "Smith v. Acme Corp.",          // from 00
  billing_ref: "A01.261",                  // from 00, or "{verify}"
  court: "S.D. Tex.",                      // Bluebook-style abbreviation from 00
  case_no: "4:26-cv-01234",                // from 00, or "Not yet filed"
  phase: "Discovery",                      // status bubble under the case name: current status only, about 40 characters at most (see Usability)
  phase_class: "discovery",                // one of: pleading, discovery, certification, dispositive, settlement, appeal, trial, prefiling
  posture: "Plaintiff",                    // from 00
  status_summary: [                        // popup "Status" bullets; see status/deadline-notes rules
    { text: "PA motion filed 9/4/26; unopposed", file: "Smith-v-Acme/docket/2026-09-04_motion-for-preliminary-approval/01_Motion-for-Preliminary-Approval.pdf", label: "PA motion" },
    { text: "Full case summary", file: "Smith-v-Acme/00-master-summary.md", label: "00 master summary" }
  ],
  next_items: [                            // card + popup "Next" bullets; see rules below
    { date: "2026-05-15", text: "Summary judgment motion due" },
    { date: null, text: "Answer was due May 1 — confirm filed" }
  ],
  next_deadline: [                         // popup "Deadline notes" bullets; see status/deadline-notes rules
    { text: "Joint CMS filed per 10/27 order — filing date {verify}" },
    { text: "Full deadlines table", file: "Smith-v-Acme/06-deadlines-and-tasks.md", label: "06 deadlines" }
  ],
  judge: { name: "Hon. Ann Doe", court: "S.D. Tex.", dept: null, notes: null },
  clients:   [{ name: "Jane Smith", role: "Named Plaintiff", contact: "..." }],
  co_counsel: [{ firm: "Firm X", attorneys: ["Jane Roe"], contact: "..." }],
  experts:   [{ name: "Dr. Smith", role: "Damages expert" }],
  opposing_counsel: [{                    // the other side's counsel, whichever side the firm is on
    firm: "Opposing Firm LLP", represents: "Acme Corp.",
    attorneys: ["Bob Jones"], address: "...", phone: "...", fax: "...", email: "...",
    source: "Answer, 2026-03-04"
  }],
  court_procedures_files: ["ND-Cal-civil-standing-order.pdf"],
  case_themes: ["..."],
  last_updated: "2026-10-14"               // date the entry was last patched
}
```

### `next_items` rules

- On the page, a card's dated Next bullets come from the calendar (the next four events whose titles match the case's tag patterns; titles beginning OFF, CANCELED, VACATED, or MOOT are skipped). `next_items` still matters: its undated items always show, its dated items past the 120-day window show marked "(case file)", and all of it shows when the calendar cannot be read. Keep it accurate, and keep calendar titles in the firm's `[Nickname] - [Description]` form so events match their case.
- An array of `{ date: "YYYY-MM-DD" | null, text: "..." }` in chronological order, 2–6 items per case.
- Only the deadlines, hearings, and filings that matter most next.
- Each `text` is a short phrase, about 60 characters or fewer, that leads with what happens: "Joint CMS due", "PA hearing, 2:00 p.m.", "Serve Acme (Rule 4(m))". Give the time for hearings.
- No calendar event IDs, file paths, rule analysis, sources, or narrative. That detail stays in the case files, reached through the links in `status_summary` and `next_deadline`.
- A short `{verify …}` tag is allowed only when the date itself is in doubt.
- Use `date: null` for an action item with no fixed date ("No trial setting", "Answer was due Oct. 12 — confirm filed"). Remove it once resolved.
- The page renders the date ("Oct 19"; the year is added when it is not the current year) and hides any dated item once its date passes. When a passed deadline still needs follow-up, replace it with an undated "confirm" item.
- Every date must be traceable to `next_deadline`, the case file, or the calendar. Never edit `nextItemsHtml(c)`, `staticNextItemsHtml(c)`, or `loadLiveNext()`, and never put the long text back on the card.

### `status_summary` and `next_deadline` rules

- Each is an array of `{ text, file?, label? }`, 3–6 items, rendered as bullets in the popup's Status and Deadline notes, matching the Next field.
- Each `text` is one line, about 80 characters or fewer. Status says where the case stands. Deadline notes carry what the Next bullets can't: open {verify}/{confirm} flags, conflicts, and items with no fixed date.
- No calendar event IDs, rule computations, source chains, or narrative in `text`. That detail lives in the case files; link to it instead. Never paste long text back into either field.
- `file` is a path from the BartleBot folder (the vault root), forward slashes, spaces as-is, to an existing `.md` note or `.pdf` in the case folder. The page builds the `obsidian://` URL. No links into `_system/` or `drafts/`, and none to `.msg` or `.docx` files. `label` is short link text (defaults to the file name without `.md`).
- The last Status item is always `{ text: "Full case summary", file: "<Case>/00-master-summary.md", label: "00 master summary" }`; the last Deadline notes item is always `{ text: "Full deadlines table", file: "<Case>/06-deadlines-and-tasks.md", label: "06 deadlines" }`. Link the controlling order, brief, or letter where a bullet rests on one.
- A plain string in either field still renders (legacy), but never write one.

### Chronology and docket stay local

The dashboard carries no chronology or docket entries. Each case's Overview tab shows a Copy path button for the case's local `_Docket and Chronology.html` (case-view skill); its contents stay on the firm's computers.

### `{verify}` discipline

If any field cannot be extracted from the case files, use `{verify}` (not an empty string, not a guess). Collect every `{verify}` flag and present them in the final summary. **A placeholder is 100x better than an invented fact.**

## Shared Data (the page's database)

| Path | Holds | Written by |
|---|---|---|
| `cases/<short_name>` | One case entry: the extraction schema above, plus `tag_patterns` (the case's calendar-matching regexes, as source strings, case-insensitive) and `todoist_project_id` (Todoist firms; `""` otherwise) | Solo: the owner's refresh. Team: the case's acting manager's `/manage-cases` run (or the owner) |
| `follows/<sha256 of email>` | `{ cases: [...] }`: the cases one person follows; the key is the SHA-256 of their lowercased email, so no email is stored | Team mode only: the firm-wide manager's run, from `team.py dashboard-follows` |
| `data/users/<id>/dashboard` | One viewer's `{ hidden, pinned, showAll, localRoot, initials, taskViews }` | The page, for that viewer only |
| `tasks/<id>` | Task List firms: one task (task-list skill, Task Documents) | The page, for Contributors and up; Claude, through the task-list skill |
| `task_views/<id>` | Task List firms: one shared saved view of the Tasks page: `{ name, conds, group, sort, by }` (task-list skill, Saved Views) | The page, for Contributors and up; Claude only when the user asks |
| `meta/people` | Task List firms: `{ people: [{ initials, name, key }] }`, one entry per row of the People table in `_system/firm-settings.md`. `key` is the SHA-256 of the person's lowercased email (the same key `follows/` uses), so no email is stored. The page uses it for the assignee pick list and to know which initials are the viewer's | Whoever publishes or rebuilds the dashboard (team mode: the firm-wide manager). Rewrite it when the People table changes |
| `meta/decisions` | `{ url, counts, when }`: the Decisions page URL, the number of decisions waiting per person (keyed by the SHA-256 of their lowercased email; `solo` in solo mode), and the time of the last manager run. The dashboard shows a viewer whose count is above zero one line near the top, "N decisions waiting (as of [time])," linking to that page | Manager runs (manage-cases skill, Step 5); each run updates only its own count |

**Access rules** (declared at publish): root `read: view, write: admin`; `data/users/{self}` `write: interact`; `tasks` and `task_views` `read: view, write: interact`. Viewers with Can edit (managers) write case entries; Contributors (everyone else) keep their own pin/hide settings; view-only viewers fall back to browser storage.

**Writing entries:** with the `ArtifactData` tool against the Case Dashboard URL (`collection: "cases"`, `doc_id: <short_name>`). Read the entry first and pass its `version` as `if_version`; use `batch` for several cases. Build the entry from the case files exactly as the extraction schema and the `next_items`, `status_summary`, and `next_deadline` rules say. Remove a closed case's entry with `delete`. A case in the database but not in the page snapshot still appears: the database wins whenever it holds at least one entry.

**Who sees what:** a viewer with a `follows/` document sees only those cases (pinned cases always; hidden cases never) unless "Show all cases" is on. A viewer with no `follows/` document (solo mode, or not yet set up) sees every case.

## Template Substitution

Load `dashboard-template.html` from this skill's folder and replace all twelve tokens. Leaving any `{{...}}` in the final page is a build failure.

### Text tokens

- **`{{DASHBOARD_TITLE}}`** (in `<title>` and `<h1>`) — default `Case Dashboard`.
- **`{{FIRM_NAME}}`** (sub-header and Co-Counsel tab copy) — plain text, e.g., `Smith & Jones LLP`; a bare `&` renders correctly in both places.
- **`{{VAULT_NAME}}`** (footer, Obsidian links, court-procedures path) — `vault.name` from `_system/firm-settings.md`, the BartleBot folder's name (default `BartleBot`).
- **`{{USER_CAL_LABEL}}`** (footer, event source tags, comments) — the user's initials, e.g., `JQR`. Display-only; the CSS class key is the literal `User`.

### Connector tokens

- **`{{CAL_PROVIDER}}`** — `calendars.provider` from firm settings: `google` or `outlook` (anything else, including an unfilled token, counts as `google`). Outlook routes calendar reads to the Microsoft 365 connector's `outlook_calendar_search`, pages through results 25 at a time, and reads each event's wall-clock time in the time zone it names (UTC is converted to the viewer's time; any other zone is shown as given).
- **`{{GCAL_SERVER}}`** (the calendar connector: Google Calendar or Microsoft 365) and **`{{TODOIST_SERVER}}`** — the connector display names confirmed in Discovery Step D. They must match the server names in the `mcp` capability declaration exactly. For a firm whose `tasks.app` is not `todoist`, set `{{TODOIST_SERVER}}` to an empty string.

### Task tokens

- **`{{TASK_APP}}`** — `tasks.app` from firm settings: `todoist`, `tasklist`, or `none`.

### Data tokens

- **`{{CALENDARS_CONFIG}}`** — two lines:
  ```js
  const DEADLINES_CAL = "<deadlines calendar id>";
  const USER_CAL = "<user calendar id>";
  ```
  Outlook: calendar names instead of IDs; `""` means the user's default calendar. A calendar shared from another person's mailbox may not be found by name; if the deadlines calendar is one, tell the user its events will be missing until it is added to their own calendar list.
- **`{{CASES_ARRAY}}`** — `const CASES = [ ... ];` with one object per case per the schema, 2-space indentation, sorted alphabetically by `short_name`.
- **`{{CASE_TAGS}}`** — an ARRAY of `{ short, patterns }` objects used to match calendar events to cases:
  ```js
  const CASE_TAGS = [
    { short: "Roe-v-Widget",     patterns: [/widget/i, /\broe\b/i] },
    { short: "Smith-v-Acme",     patterns: [/\bacme\b/i, /smith/i] }
  ];
  ```
  Derive patterns from the short name, the caption's distinctive words, and the calendar nickname in protocols.md Section 11. Use word boundaries for short or common words.
- **`{{CASE_TODOIST_MAP}}`** — `const CASE_TODOIST_MAP = { "Smith-v-Acme": "<project id>", ... };` (Todoist firms); `const CASE_TODOIST_MAP = {};` otherwise.

### Validation before publishing

Work on a copy in the outputs directory named `case-dashboard.html`, then:

1. Confirm zero occurrences of `{{`.
2. Extract the two JavaScript `<script>` blocks (the plain `<script>` tags, not the JSON manifest tag), join them, and run `node --check`.
3. Evaluate the `const CASES = [ ... ];` array with `new Function(... + '; return CASES;')`; confirm the entry count equals the confirmed inventory and the `short_name:` count matches.
4. Confirm every case has a `next_items` array whose entries each have a `date` (YYYY-MM-DD or null) and a non-empty `text`, and that `status_summary` and `next_deadline` are each non-empty arrays whose entries have a non-empty `text`; confirm every `file` exists under the BartleBot folder (`test -f` with device_bash).
5. Confirm zero occurrences of `cowork` and of `mcp__` (no connector UUIDs).
6. Confirm the file starts with `<title>` and contains no `<!doctype>`, `<html>`, `<head>`, or `<body>` tag.
7. Confirm `function parseTaskDate` and `function parseGCalDate` are present and that no `new Date(` call takes a `dueDate` argument directly.
8. Confirm `const TASK_APP` receives the firm's `tasks.app` value, and that the `mcp` declaration you will publish names the Todoist server only when that value is `todoist`.
9. Confirm `function dtStart` is present and is called only behind `DASH_TASKS`, and that no `{{TASK_LIST_URL}}` token or `TASK_LIST_URL` constant remains (both were removed in v1.7.0).
10. Confirm the manifest tag appears exactly once and reads `{"permissions": ["notifications"]}`, and that the page names no other desktop permission (`full-access`, `overlay`, `shortcuts`, `menu-bar`).

If any check fails, fix it before publishing.

## Publishing

Load the `artifact-capabilities` skill before the first publish (it governs the `capabilities` declaration). Then call the `Artifact` tool:

- **First build:** `action: "publish"`, `file_path` = the outputs copy, `icon: "calendar"`, a one-sentence `description` ("Live case overview with <Google or Outlook> Calendar and Todoist integration."; for other task apps, without Todoist), and
  ```json
  "capabilities": {
    "mcp": { "servers": [
      { "server": "<GCAL_SERVER>",    "tools": ["list_events"] },   // Outlook: "Microsoft 365", ["outlook_calendar_search"]
      { "server": "<TODOIST_SERVER>", "tools": ["find-tasks", "find-tasks-by-date"] }
    ] },
    "db": { "rules": [
      { "path": "", "read": "view", "write": "admin" },
      { "path": "data/users/{self}", "write": "interact" },
      { "path": "tasks", "read": "view", "write": "interact" },
      { "path": "task_views", "read": "view", "write": "interact" }
    ] },
    "user": { "scopes": ["profile", "email"] },
    "desktop": {}
  }
  ```
  For a firm whose `tasks.app` is `tasklist` or `none`, publish WITHOUT the Todoist entry: `"mcp": { "servers": [ { "server": "<GCAL_SERVER>", "tools": ["list_events"] } ] }` (Outlook: `["outlook_calendar_search"]`), the rest unchanged. The `tasks` rule lets Contributors add, edit, complete, and reschedule tasks on a Task List firm; case entries stay admin-write. It is harmless on other firms (the collection stays empty), so keep it in every declaration. The `task_views` rule does the same for shared saved views on the Tasks page. `desktop`, with the manifest tag in the page, lets a person who installs the dashboard as a desktop app turn on task reminders there (Task List firms); the page asks for the notifications permission and no other. If a publish is refused because of the `desktop` entry, publish without it and tell the user that desktop reminders are not available. Changing `calendars.provider` later means a republish with the full `capabilities` declaration and the new `{{CAL_PROVIDER}}` and `{{GCAL_SERVER}}`.
  Record the returned URL in protocols.md Section 11 as "Case Dashboard URL". Then write every case entry (and, in team mode, the `follows/` documents; on a Task List firm, `meta/people`) with one `ArtifactData` batch, and verify: list `cases` at `as_level: "view"` (readable), and try one case update at `as_level: "interact"` (must be refused). On a Task List firm, also list `tasks` at `as_level: "view"`, and set and then delete one test task, and one test document in `task_views`, at `as_level: "interact"` (all must succeed).
  A Task List firm may publish the dashboard before it has any case (setup does this, because tasks cannot be written until the dashboard exists): `const CASES = [];`, `const CASE_TAGS = [];`, an empty Todoist map, and inventory count zero. Record the URL in `tasks.page_url` (firm settings) and in protocols §12 as well as §11.
- **Sharing (team mode):** the owner shares the page from its Share menu: **Can edit** for case managers, **Contributor** for everyone else.
- **Refresh of case data:** write the changed `cases/` entries with `ArtifactData`; do not republish the page.
- **Template change or rebuild of an existing dashboard:** pass `url` = the recorded Case Dashboard URL, `file_path`, and a short `label`. OMIT `capabilities` and `icon` so the stored declaration and icon carry forward (pass the full declaration above only when upgrading a dashboard published before the database existed, when upgrading a dashboard whose stored rules lack the `tasks` rule (published before v1.7.0) on a Task List firm, when upgrading a Task List firm's dashboard published before v2.17.0 (to add the `task_views` rule and `desktop`; write `meta/people` in the same session), or when `tasks.app` changed to or from `todoist` since the last publish, so the `mcp` servers match the new task app). If the publish is refused because the artifact changed since your copy, read the live version (`action: "read"`), re-apply the changes to it, and publish again.
- **Decisions pointer (v2.9.0):** the line that links to the Decisions page is part of the template. A dashboard published from an earlier template does not show it until it is republished from this one, as a template change above (same URL; `capabilities` and `icon` omitted). The `meta/decisions` document needs no new rule: managers write it with Can edit, and every viewer can read it.
- **Rebuild of a dashboard built before v1.8.0:** case entries written then carry `defense_counsel`. When rebuilding from this template, rewrite each `cases/` entry with the field renamed to `opposing_counsel` (read the entry, rename the field, `set` it with `if_version`), or the Opposing Counsel tab shows nothing for that case.
- **After every successful publish:** copy the published file to `_system/dashboard/case-dashboard_source_<today>.html` and delete the previous source copy. If `rm` fails with "Operation not permitted", request delete permission for the folder first. The source copy must always match what is live.
- **If the publish fails or the `Artifact` tool is unavailable:** do not replace or delete the existing source copy. Save the patched file as `_system/dashboard/case-dashboard_PENDING-PUSH_<today>.html` and say so at the top of the report.
- After publishing, say in one sentence what changed. Do not paste the URL unless the user asks.

## Incremental Weekly Refresh (Opt-In)

*Solo mode only. In team mode, manager runs keep the case entries current and this task is not offered.* The refresh writes changed `cases/` entries with `ArtifactData` rather than republishing the page; where the prompt below says to patch and publish, write the entries instead.

If the user opts into a weekly refresh, the user creates the scheduled task in the desktop app; Claude does not create it (setup Step 10 says why and gives the steps):

- Name: `refresh-case-dashboard`
- Schedule: Mondays, 7:00 a.m. local (or the user's choice)
- Prompt: the **Incremental Refresh Prompt** below, with the dashboard URL, calendar IDs, and BartleBot folder path filled in, saved to `_system/scheduled-task-prompts/refresh-case-dashboard.md`. A scheduled run cannot ask the user questions, so the prompt must carry those values rather than deferring to protocols.md for them. Then follow setup Step 10, items 2–4.

### Incremental Refresh Prompt

```
INCREMENTAL weekly refresh of the Case Dashboard, a claude.ai artifact at
<Case Dashboard URL>, plus a calendar-versus-case-file audit. Patch only what
has changed; do NOT rebuild the CASES array. Load the bartlebot:case-dashboard
skill and follow its Page Format, next_items rules, Validation, and Publishing
sections.

1. CALENDAR PASS — FIRST, before reading any case file. Pull all events from
   the Deadlines calendar (<id>) and the user calendar (<id>) for the next 120
   days (protocols §11 Search: Google list_events, orderBy startTime, pageSize 100; Outlook outlook_calendar_search, paged); extend past 120 days for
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
   entry. Todoist firms only: a new active case with no Todoist mapping: add
   it with an empty Todoist mapping (the card shows "no project mapped"),
   publish everything else, and ask in the report which project to map. Never
   hold the whole publish for one unmapped case.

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
- Todoist firms: every Todoist-mapped case shows tasks; unmapped cases show a "no project mapped" note. Task List firms: every task panel reads the dashboard's `tasks` collection. No task app: every task panel shows "No task app".
- Every case has at least one `CASE_TAGS` pattern.

### Accuracy

- No invented data. Use `{verify}` whenever a field is missing.
- Judge names in full honorific form ("Hon. Ann Doe").
- Court names in Bluebook-style abbreviation ("N.D. Cal.").
- The calendar is the system of record for dates, times, and settings. Where a case file and the calendar disagree on a date, the calendar controls and the case file is corrected — unless an order in `docket/` contradicts the calendar, which is surfaced to the user rather than resolved by rule.
- A calendar entry is not a primary source. Adopt its date; do not treat it as documented until the underlying order is filed in `docket/`.
- Never write to the calendar during a build or refresh. Propose corrections and wait.

### Usability

- CASES sorted alphabetically by `short_name`.
- `phase_class` drawn from the fixed list above so the badge colors stay consistent.
- `phase` is the colored status bubble under the case name. It flags the current status in a few words and should fit along the top of the card: about 40 characters at most ("Discovery"; "MSJ pending"; "Final approval hearing 12/4/26"). It may carry one upcoming key date. It never lists past events or several deadlines; those belong in `status_summary` and `next_items`. When the master summary's Phase line is longer, shorten it for this field rather than copying it. A rebuild or refresh rewrites any stored `phase` longer than that.
- CASE_TAGS patterns specific enough to avoid cross-matching ("Smith" alone is too broad).

## Integration Notes

- This skill assumes `/setup` has created `_system/protocols.md`. If it is missing, stop and direct the user to `/setup`.
- For firms with multiple attorneys, each attorney builds a dashboard from their own account, using the firm deadlines calendar plus their personal calendar. The CASES metadata is the same for everyone.
- The dashboard is read-only. It does not modify case files, tasks, or calendar events.

## Troubleshooting

| Symptom | Likely cause | Fix |
|---------|--------------|-----|
| Panels say live data needs connector access | Page opened outside claude.ai, viewer not signed in, or connectors not allowed for the page | Open on claude.ai while signed in and allow Google Calendar (and Todoist, for Todoist firms) when prompted |
| Calendar or Todoist fails after working before | Connector renamed, disconnected, or reconnected under a different name | Check the `artifact-capabilities` roster; if the name changed, update `GCAL_SERVER`/`TODOIST_SERVER` in the page and republish with a matching `capabilities` declaration |
| Card shows no events though events exist | CASE_TAGS pattern too narrow | Add patterns for that case's calendar nickname |
| A card's Next shows an old or missing date though the calendar is right | The event title doesn't match the case's tag patterns (matching uses the title only), or it starts with OFF/CANCELED/VACATED/MOOT | Retitle the event in the `[Nickname] - [Description]` form, or add the nickname to the case's `tag_patterns` |
| Card shows no tasks though Todoist has tasks | CASE_TODOIST_MAP missing or wrong project ID | Check protocols.md Section 12 |
| Task panels show dashboard tasks or "No task app" on a Todoist firm, or the reverse | `TASK_APP` in the page does not match `tasks.app` in firm settings | Rebuild from the template with the right `{{TASK_APP}}`, and republish with the full `capabilities` declaration for that task app |
| Task List firm: people cannot add or check off tasks | The stored `db` rules lack the `tasks` rule, or the person has View access only | Republish with the full `capabilities` declaration above; share the dashboard with them as Contributor |
| Task List firm: a saved view "could not be shared" and was saved for one person only | The stored `db` rules lack the `task_views` rule (dashboard published before v2.17.0), or the person has View access only | Republish with the full `capabilities` declaration above; share the dashboard with them as Contributor |
| Task List firm: no desktop reminders | Reminders appear only in the installed desktop app while it is running, after the person presses "Turn on reminders" on the Tasks page; the task must have a reminder set, be assigned to that person (or to no one), and the person's initials must be known to the page. Or the stored declaration lacks `desktop` | Check each in that order. If the Tasks page in the installed app shows no reminder line at all, republish with the full `capabilities` declaration above; if it still shows none, republish once more with `contract: "latest"` (a page keeps the runtime version it was first published on) |
| Task List firm: "My tasks" is empty, or the assignee box offers no names | `meta/people` has not been written, or the viewer's email is not in the People table | Write `meta/people` (Shared Data); the viewer can also enter their initials at the left of the Tasks page |
| Task List firm: panels show only a link to a Task List page | Dashboard built from a template before v1.7.0 | Rebuild from the current template, republish with the full declaration, and run the task-list skill's "Move Tasks from an Old Task List Page" |
| Refresh reintroduces stale data | Source copy drifted from the live page (a publish without a source-copy update) | Read the live page with the Artifact tool, rebuild the source copy from it, then re-apply the changes |
| Publish refused | The artifact changed since your copy | Read the live version, re-apply the changes, publish again |
| All-day event shows one day early | The connector returns all-day dates as UTC-midnight ISO strings | Keep the template's `parseGCalDate` helper when editing |
| Copy path pastes as a search (File Explorer or the browser treats it as a search term) | No Folder location set, or a dashboard built before v1.8.0 (which copies a folder-relative path) | Click **Folder location** beside Show all cases and paste the folder's full path from File Explorer's address bar; rebuild older dashboards from the current template |
| Obsidian link does nothing | Browser blocked the custom-scheme link, or Obsidian not running | Use claude.ai's "open links in default browser" option; confirm the Obsidian vault name matches `vault.name` in firm settings |
