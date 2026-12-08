---
name: task-list
description: The built-in Task List — tasks kept in the Case Dashboard, a private claude.ai page, for firms that do not use Todoist (firm settings set tasks.app to tasklist). Adds, finds, completes, reschedules, and deletes tasks in the dashboard's database for every other skill, and covers start dates, repeating tasks, labels, assignees, saved views, and desktop reminders. MANDATORY TRIGGERS — task list, my tasks, add a task, add tasks, to-do, todo, to do list, what's due, mark done, complete the task, reschedule the task, start date, repeating task, recurring task, saved view, task reminder, build the task list, set up the task list. Read it before any skill creates or changes a task while firm-settings.md sets tasks.app to tasklist.
---

# Task List

For firms that chose the built-in task list instead of Todoist in setup (`tasks.app: tasklist` in `_system/firm-settings.md`). The tasks live in the **Case Dashboard**: each task is a document in the dashboard's own database (collection `tasks`), and the dashboard shows them live in This Week, on its Tasks page, and in each case's Overview (Next tasks) and Tasks tab. People add, edit, complete, and reschedule tasks there, and show or hide a task's subtasks with the arrow beside it (subtasks start hidden; the arrow shows them); Claude reads and writes the same documents with the `ArtifactData` tool. There is no separate Task List page (retired in v1.7.0: two task surfaces were one too many). Everything else in protocols §12 (confirmation table, priorities, one list per case, no tasks for the opposing side's deadlines) applies unchanged.

What the dashboard does not do: send phone notifications, take tasks by email, or sync with a calendar. Desktop reminders appear only on a computer where the dashboard is installed as a desktop app, and only while that app is running (Reminders, below), so the daily brief is still what surfaces tasks that are due. Task titles are stored on claude.ai, so keep them short and factual (case folder name, the action, the deadline), never privileged detail; put detail in the case files. The page edits every field people set (title, case, subtask-of, start date, due date, due time, priority, assignee, label, repeat, reminder, notes); deleting a task is done by asking Claude.

## Settings

```
tasks:
  app: tasklist
  page_url: "https://claude.ai/artifact/…"   # the Case Dashboard URL (setup writes it)
```

The same URL is recorded in protocols §11 ("Case Dashboard URL") and §12. If `page_url` is empty, run "Set Up" below before writing any task. If `page_url` still points to an old standalone Task List page (a firm set up before v1.7.0), run "Move Tasks from an Old Task List Page" first.

## Task Documents

Collection `tasks`, one document per task. Document id: `<Case-Folder>--<YYYYMMDD>-<short-slug>` for tasks Claude creates (`_firm--…` for firm tasks); the dashboard mints its own ids for tasks added on the page.

| Field | Value |
|---|---|
| `title` | The action, with the deadline where one drives it: "Draft opposition to motion to dismiss — due June 8, 2026" |
| `case` | The case folder name (`Smith-v-Acme`, the dashboard's `short_name`), or `""` for a firm task |
| `start` | `YYYY-MM-DD`, or `""`: the day work on the task begins (Start Dates). Never later than `due` |
| `due` | `YYYY-MM-DD`, or `""` |
| `due_time` | `HH:MM` (24-hour) or `""` |
| `priority` | 1–4, as protocols §12 (2 is the default) |
| `parent` | The parent task's id for a subtask, else `""` |
| `assignee` | Initials, or `""` |
| `label` | One short label for the kind of work (`Brief`, `Discovery`), or `""` (Labels and Assignees) |
| `repeat` | `""`, `daily`, `weekdays`, `weekly`, `monthly`, or `yearly` (Repeating Tasks) |
| `repeat_every` | A whole number from 1 to 99: every N days, weeks, months, or years. 1 when absent; ignored for `weekdays` |
| `repeat_dom` | `monthly` and `yearly` only: the day of the month the series falls on (1–31), so a short month does not shift the months after it. `0` otherwise |
| `series` | The id of the first task in a repeating series; `""` on that first task and on a task that does not repeat |
| `remind` | `""`, `start`, `due`, or `both`: a desktop reminder on the start date, the due date, or both (Reminders) |
| `remind_time` | `HH:MM` (24-hour); `09:00` when absent |
| `notes` | Short plain text; cite the source document, not its contents |
| `status` | `open` or `done` |
| `created_at`, `completed_at` | ISO timestamps (`completed_at` `""` while open) |
| `created_by` | Initials of the user whose session wrote it (`page` for tasks added on the dashboard) |
| `source` | The document or email the task came from (path or message subject), or `""` |

Dates are local calendar dates as strings. Never convert them through UTC.

A task written before v2.17.0 has none of `start`, `label`, the `repeat` fields, `series`, or the `remind` fields. The page reads a missing field as empty: no start date, no label, does not repeat, no reminder. Write only the fields a task needs; an `update` leaves the others as they are.

## Start Dates

A task with a `start` date is **in progress** from that date through its due date. Use it for work that takes more than a day. A brief due December 15 that the lawyer will begin on December 1 gets `start: 2026-12-01` and `due: 2026-12-15`, and it shows in the day's list on each of those fifteen days.

- **A day's list** (the Tasks page's Today view, and any day picked from its seven-day strip) shows the open tasks in progress that day, the tasks due that day, and, on today only, every overdue task. A task with no start date shows on its due date and, once overdue, on today until it is checked off.
- **Any skill that lists what a person has to do today** (daily brief, morning run) lists both kinds: tasks due today or overdue, and tasks in progress today, marked "in progress, due [date]."
- Set `start` when the user gives a start date or says when work begins. Do not supply one the user did not give. In the protocols §12 confirmation table, add a **Start** column when any proposed task has a start date.
- `start` is never later than `due`; the page ignores one that is. A task with a start date and no due date stays in progress until it is checked off.
- Moving a task's due date moves its start date by the same number of days, so the working period keeps its length. The page does this when a person reschedules from the list; do the same in an `update` unless the user gives both dates.
- A subtask carries its own dates. In a day's list the page shows a task's open subtasks under it whatever their dates.

## Repeating Tasks

`repeat` makes a task recur: `daily`, `weekdays` (Monday through Friday), `weekly`, `monthly`, or `yearly`, with `repeat_every` for every second week, every third month, and so on. A repeating task must have a due date.

**The next occurrence is created when the current one is checked off, never on a schedule.** Until someone completes it, a series has one open task, which shows as overdue once its date passes. The page creates the next occurrence when a person checks the box. When Claude completes a repeating task, Claude creates it, in the same `batch` as the completion:

1. **Next due date.** Start from the completed task's `due` and add the interval (for `weekdays`, move to the next weekday); repeat until the date falls after today. A weekly task due Monday, December 7 that is completed on Wednesday, December 16 comes back on Monday, December 21. For `monthly` and `yearly`, the day of the month is `repeat_dom` (the due date's own day when `repeat_dom` is `0`), or the last day of a month that is shorter.
2. **Next start date.** If the completed task had a `start`, the new `due` minus the same number of days. Otherwise `""`.
3. **Document id.** `<series>--<YYYYMMDD of the new due date>`, where `<series>` is the completed task's `series`, or its own id when `series` is empty. If a document with that id already exists, the page or another person has already created the next occurrence: write nothing.
4. **Fields.** Copy `title`, `case`, `parent`, `priority`, `assignee`, `label`, `notes`, `due_time`, `repeat`, `repeat_every`, `repeat_dom`, `remind`, and `remind_time`. Set `series`, `status: open`, `created_at` to now, `completed_at: ""`, `created_by`, and `source: ""`.

Subtasks are not copied to the next occurrence. To stop a series, set `repeat` to `""` on its open task. When setting `repeat` to `monthly` or `yearly`, set `repeat_dom` to the due date's day of the month.

## Labels and Assignees

- `label` holds one short word or phrase for the kind of work ("Brief", "Discovery", "Deposition"), so a saved view can gather that work across cases. It is optional, and it never names the case; the `case` field does that (protocols §12, Tags and Labels). Set a label only when the user asks for one.
- `assignee` holds initials. The page offers the firm's people as a pick list and learns which initials are the viewer's from `meta/people` (case-dashboard skill, Shared Data); a viewer it cannot match types their initials once on the Tasks page. "My tasks" and reminders rely on them.

## Saved Views

The Tasks page has four built-in views (Today, Next 7 days, My tasks, All open), one view for each case with open tasks, and the saved views people build there. A saved view has a name, up to six conditions that must all match, a grouping, and a sort order.

- A **private** view is kept with the viewer's own settings (`data/users/<id>/dashboard`, field `taskViews`). Claude cannot read or write it.
- A **shared** view is a document in the `task_views` collection: `name`, `conds`, `group` (`none`, `case`, `assignee`, or `due`), `sort` (`due`, `priority`, or `start`), and `by` (the creator's initials). Every viewer sees it; Contributors and up can change or delete it.
- Each entry in `conds` is `{ f, op, v }`. `op` is `is` or `isnot`. `f` and its values: `case` (a case folder name, or `""` for firm tasks); `assignee` (initials, `@me` for the viewer, or `""` for unassigned); `priority` (`1`–`4`); `label` (the label text); `status` (`progress`, `notstarted`, `duetoday`, or `overdue`); `due` (`today`, `week`, `month`, or `none`); `repeat` (`yes`).

Create or change a shared view only when the user asks: `set` the document in `task_views` and tell the user its name.

## Reminders

`remind` asks for a desktop reminder on a task's start date, its due date, or both, at `remind_time`. Reminders have limits the user must know before relying on them:

- They exist only on a computer where the person has installed the Case Dashboard as a desktop app (from the Claude desktop app) and turned reminders on there. The Tasks page shows the button.
- They appear only while that app is running. A reminder whose time passed while the app was closed appears when the app is next opened that same day; after that day it does not appear.
- A reminder goes to the person the task is assigned to. An unassigned task reminds everyone who has reminders on.
- There are no phone notifications and no email.

Set `remind` only when the user asks for a reminder, and say these limits once when they do. A court deadline is never left to a reminder: it goes on the deadlines calendar (protocols §11).

## Operations

Load `ArtifactData` with ToolSearch the first time. Every call uses `url` = `tasks.page_url` (the Case Dashboard).

- **Duplicate check, then create.** Query `tasks` for `case == <Case-Folder>` and `status == open`; if an open task already describes the same action, report it instead of adding another. After the user confirms the §12 table, write the new tasks in one `batch` of `set` operations.
- **Find.** `query` with `where` filters: by `case`, by `status`, by `due` (`<=` today for due and overdue; `<=` today + 7 for the week), and by `start` (`<=` today, `status` open, for tasks in progress; leave out any whose `due` is before today, which are overdue). The daily brief, the morning run, and the status briefing use this.
- **Complete.** `update` `{status: "done", completed_at: <now>}`. If the task repeats, create its next occurrence in the same batch (Repeating Tasks).
- **Reschedule or edit.** `update` only the changed fields. Moving `due` on a task that has a `start` moves `start` by the same number of days (Start Dates).
- **Delete** (closing a case, or a task entered in error): only after the user approves the list; `delete` each document, in one `batch`.
- Never write the dashboard's `cases/`, `follows/`, `meta/`, or `data/` documents from this skill; those belong to the case-dashboard skill and team mode.
- A scheduled run without `ArtifactData`, or a write refused for permissions: write nothing, and list the tasks that need adding or changing in the run's report.

## Set Up (setup, or when `page_url` is empty)

Tasks cannot be written until the dashboard exists, so a Task List firm builds the Case Dashboard first, even with no cases yet.

1. If protocols §11 already records a Case Dashboard URL, use it: confirm its stored declaration includes the `tasks` and `task_views` rules and `desktop` (case-dashboard skill, Publishing; republish with the full declaration if not), and skip to step 3.
2. Otherwise build and publish the dashboard with the case-dashboard skill, with `{{TASK_APP}}` = `tasklist`. It may have zero cases (`const CASES = [];`).
3. Record the URL in `tasks.page_url` (firm settings), protocols §11 ("Case Dashboard URL"), and protocols §12, and tell the user the page is private until they share it.
4. Check it: one `ArtifactData` `list` of `tasks` (expect empty, unless tasks were moved in).
5. Team mode: the owner shares the dashboard with each team member as Contributor (Can edit for case managers), so everyone can add and check off tasks; Viewers can read only.
6. Write `meta/people` from the firm settings People table (case-dashboard skill, Shared Data), so the assignee pick list and "My tasks" work.

## Move Tasks from an Old Task List Page (one time, firms set up before v1.7.0)

Before v1.7.0 the tasks lived on a separate Task List page. To move them into the dashboard:

1. Rebuild the dashboard from the current template and republish it with the full `capabilities` declaration (case-dashboard skill), so the page shows tasks and the `tasks` rule is stored.
2. `ArtifactData` `list` every document in `tasks` on the old page (`url` = the old `tasks.page_url`), following `next` until the listing ends. Count them.
3. Write them to the dashboard (`url` = the Case Dashboard URL) with `batch` `set` operations, same document ids and fields, in batches the tool accepts. Then `list` `tasks` on the dashboard and confirm the count matches.
4. Set `tasks.page_url` to the dashboard URL in firm settings and in protocols §12.
5. Tell the user the old Task List page is retired; leave it in place (do not delete it) until the user has checked the dashboard, and let them delete it themselves.

## Moving Between Todoist and the Task List

Changing `tasks.app` does not move tasks. To switch, list the open tasks in the old system for the user, and add them to the new one only after the user confirms the list. Switching to or from `todoist` also means republishing the dashboard with the matching `capabilities` declaration (case-dashboard skill).
