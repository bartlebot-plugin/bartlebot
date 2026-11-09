---
name: status-briefing
description: Prepare a short summary memo on tasks and status in current cases. If no argument is provided, include all cases. If the argument names a case group, include only that group's cases (Case Groups table in _system/case-index.md). Saves output as a Markdown memo file in the case directory.
argument-hint: '<optional: a case-group name from the case index, or specific case names>'
---

# Status Briefing Command

Prepare a concise status briefing memo covering current cases.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team` and no argument is given, include only the cases the user follows (`team.py followed --email <signed-in email>`; team-mode skill), and say so in the memo's first line. "All cases" includes every active case. The memo is a new file, saved as Step 5 says.

## Step 1: Determine Scope

- **If no argument is provided**: Include all active cases listed in `_system/case-index.md`.
- **If a case-group name is specified** (e.g., "Data Privacy"): Look up the group's members in the **Case Groups** section of `_system/case-index.md`. The index is the single source of truth for group membership — when cases join or leave a group, update the index, not this command.
  - Fallback: if case-index.md has no Case Groups section or the named group is missing, ask the user which cases belong to the group and suggest adding it to the index.
- **If specific case names are provided**: Include only those cases.

## Step 2: Check the Calendar First

Before reading any case file, pull all events from the Deadlines and personal calendars for the next 120 days (protocols §11, "Calendar Tools by Provider": Search; Outlook pages 25 events at a time). The calendar is the system of record for dates and is routinely ahead of the case-analysis files — a briefing built from files alone will report hearings that moved weeks ago.

For every case in scope, compare the calendar's hearings and deadlines against `06-deadlines-and-tasks.md`. Where they disagree on a date, time, or setting, **the calendar controls**: use the calendar's date in the briefing, correct the case file, and note the correction in the briefing. Where an order in `docket/` contradicts the calendar, report both and flag it rather than choosing. See `_system/protocols.md` Section 11, "The Calendar Is the System of Record for Dates."

## Step 3: Gather Case Status

For each case in scope, review the case analysis files and gather:

1. **Case name and court**
2. **Current procedural posture** (e.g., "pending motion to dismiss," "discovery phase," "awaiting ruling")
3. **Recent developments** — What has happened since the last update? Check chronology, recent filings, and orders.
4. **Pending deadlines** — List upcoming deadlines with dates, sorted by urgency.
5. **Open action items** — What tasks are outstanding? Read the case's open tasks per `tasks.app`: Todoist, the case's project (project ID in `_system/protocols.md` Section 12; `find-tasks` by project); Task List, the task-list skill's Find (`case` = the case folder, `status` open); `none`, skip. Also read the discovery status file. Do not source tasks from `06-deadlines-and-tasks.md`; it carries deadlines and open questions, not tasks.
6. **Upcoming hearings** — Any scheduled hearing dates.
7. **Key issues or risks** — Flag anything requiring immediate attention or strategic decisions.

## Step 4: Draft the Memo

Format the memo as follows:

```markdown
# Case Status Briefing
**Date:** [today's date]
**Scope:** [All Cases / [Group] Cases / Specified Cases]

---

## [Case Name]
**Court:** [court name]
**Posture:** [current procedural posture]

### Recent Developments
[2-4 sentences summarizing recent activity]

### Pending Deadlines
- [Date] — [deadline description]
- [Date] — [deadline description]

### Open Action Items
- [action item]
- [action item]

### Upcoming Hearings
- [Date] — [hearing description]

### Key Issues
- [issue or risk requiring attention]

---

[Repeat for each case]
```

## Step 5: Save the Memo

Save the memo as a Markdown file in `_references/status-briefings/`:
- Filename: `YYYY-MM-DD_Status_Briefing.md`
- If a case-group scope, use: `YYYY-MM-DD_[Group]_Status_Briefing.md` (e.g., `YYYY-MM-DD_Data_Privacy_Status_Briefing.md`)

Present the completed memo to the user.
