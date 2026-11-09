---
name: case-dashboard
description: Build (or refresh) the live Case Dashboard claude.ai artifact for the user. Discovers the user's calendars and, for Todoist firms, Todoist projects, inventories every active case in the BartleBot folder, extracts per-case metadata from the case analysis files, and assembles a self-contained HTML dashboard with live calendar integration and live Todoist tasks (or a link to the task list). Run once to create the dashboard; re-run any time to rebuild from current case data.
argument-hint: '<optional: leave blank for interactive setup, or pass "refresh" to skip questions and use existing config>'
---

# Build Case Dashboard

This command builds a Case Dashboard as a private claude.ai artifact. The page fetches calendar events (Google Calendar, or Outlook through the Microsoft 365 connector — `calendars.provider`) (and, when `tasks.app` is `todoist`, Todoist tasks) live through its `mcp` capability every time it opens; for a Task List firm the tasks live in the dashboard's own database and its task panels show and edit them, and with no task app they say so. It displays a card grid of every active case, each with short dated "Next" bullets and drill-down tabs (Overview, Tasks, Events, Judge, Clients, Co-Counsel, Experts, Opposing Counsel, Procedures).

Invocation: `/case-dashboard $ARGUMENTS`

Before doing anything, load the `case-dashboard` skill. This command is the entry point; the skill holds the build protocol, the page format, the template, the extraction schema, and the publishing steps.

---

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, one person owns the dashboard page (the person who first published it): only the owner builds it, changes its template, and shares it (Can edit for case managers, Contributor for everyone else). Case data lives in the page's database, and each manager's `/manage-cases` run updates the entries for their own cases (case-dashboard skill, "Shared Data"); the firm-wide manager's run keeps everyone's followed-case lists current. A manager who runs this command refreshes only their own cases' entries; anyone else is told who owns the dashboard.

## Step 1: Prerequisites Check

Confirm that the BartleBot folder exists and has a `_system/` subfolder. If not, tell the user to run `/setup` first and stop.

Check whether a dashboard already exists:

1. Look for "Case Dashboard URL" in `_system/protocols.md` Section 11, and for a source copy in `_system/dashboard/`.
2. If neither is recorded, call the `Artifact` tool with `action: "list"` and look for an artifact titled "Case Dashboard".
3. If one exists, ask the user: *rebuild from scratch* or *refresh* (diff-only update)? For a refresh, follow the skill's Incremental Refresh Prompt instead. A rebuild republishes to the SAME URL so the link the user already has keeps working.

## Step 2: Discover Configuration

Follow the skill's **Configuration Discovery** section:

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

Extract per the skill's schema and `next_items` rules. Flag anything unverifiable with `{verify}` — a placeholder is 100x better than an invented fact.

## Step 4: Present Inventory for Confirmation

Show a compact table of the cases found, with each case's phase and `next_items` bullets. Ask the user to confirm and to name any case to exclude. **PAUSE** for confirmation.

## Step 5: Assemble the Page

Load `dashboard-template.html` from the skill's folder and replace all twelve tokens per the skill: `{{DASHBOARD_TITLE}}`, `{{FIRM_NAME}}`, `{{VAULT_NAME}}`, `{{USER_CAL_LABEL}}`, `{{CAL_PROVIDER}}`, `{{GCAL_SERVER}}`, `{{TODOIST_SERVER}}`, `{{TASK_APP}}`, `{{CALENDARS_CONFIG}}`, `{{CASES_ARRAY}}`, `{{CASE_TAGS}}`, `{{CASE_TODOIST_MAP}}`. Save the result in the outputs directory as `case-dashboard.html` and run the skill's Validation checks.

## Step 6: Publish

Follow the skill's **Publishing** section: first build with `icon` and the `mcp` `capabilities` declaration (the Todoist server only for Todoist firms); rebuilds to the recorded URL with `capabilities` and `icon` omitted, unless the task app changed to or from Todoist, which needs the full declaration again. After a successful publish, save the source copy to `_system/dashboard/` and record the URL in protocols.md Section 11.

## Step 7: Offer Weekly Refresh (Opt-In)

Ask: *Do you want the dashboard refreshed weekly from your case files and calendar?* Default yes. If yes, write the `refresh-case-dashboard` prompt per the skill (dashboard URL and calendar IDs filled in), save it to `_system/scheduled-task-prompts/`, and walk the user through creating the task in the desktop app (setup Step 10); Claude does not create it. If no, tell the user they can ask Claude to "refresh the dashboard" at any time.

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
