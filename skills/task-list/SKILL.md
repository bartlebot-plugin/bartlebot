---
name: task-list
description: The built-in Task List — a private claude.ai page that holds the firm's case tasks for firms that do not use Todoist (firm settings set tasks.app to tasklist). Creates the page, and adds, finds, completes, reschedules, and deletes tasks in its database for every other skill. MANDATORY TRIGGERS — task list, my tasks, add a task, add tasks, to-do, todo, to do list, what's due, mark done, complete the task, reschedule the task, build the task list, set up the task list. Read it before any skill creates or changes a task while firm-settings.md sets tasks.app to tasklist.
---

# Task List

For firms that chose the built-in task list instead of Todoist in setup (`tasks.app: tasklist` in `_system/firm-settings.md`). The tasks live in the **Case Dashboard**: each task is a document in the dashboard's own database (collection `tasks`), and the dashboard shows them live in This Week, See all tasks, each case's Overview (Next tasks) and Tasks tab. People add, edit, complete, and reschedule tasks there, and show or hide a task's subtasks with the arrow beside it (subtasks start hidden; the arrow shows them); Claude reads and writes the same documents with the `ArtifactData` tool. There is no separate Task List page (retired in v1.7.0: two task surfaces were one too many). Everything else in protocols §12 (confirmation table, priorities, one list per case, no tasks for the opposing side's deadlines) applies unchanged.

What the dashboard does not do: send reminders or phone notifications. The daily brief is what surfaces tasks that are due. Task titles are stored on claude.ai, so keep them short and factual (case folder name, the action, the deadline), never privileged detail; put detail in the case files. The page edits every field people set (title, case, subtask-of, due date, priority, assignee, notes); deleting a task is done by asking Claude.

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
| `due` | `YYYY-MM-DD`, or `""` |
| `due_time` | `HH:MM` (24-hour) or `""` |
| `priority` | 1–4, as protocols §12 (2 is the default) |
| `parent` | The parent task's id for a subtask, else `""` |
| `assignee` | Initials, or `""` |
| `notes` | Short plain text; cite the source document, not its contents |
| `status` | `open` or `done` |
| `created_at`, `completed_at` | ISO timestamps (`completed_at` `""` while open) |
| `created_by` | Initials of the user whose session wrote it (`page` for tasks added on the dashboard) |
| `source` | The document or email the task came from (path or message subject), or `""` |

Dates are local calendar dates as strings. Never convert them through UTC.

## Operations

Load `ArtifactData` with ToolSearch the first time. Every call uses `url` = `tasks.page_url` (the Case Dashboard).

- **Duplicate check, then create.** Query `tasks` for `case == <Case-Folder>` and `status == open`; if an open task already describes the same action, report it instead of adding another. After the user confirms the §12 table, write the new tasks in one `batch` of `set` operations.
- **Find.** `query` with `where` filters: by `case`, by `status`, and by `due` (`<=` today for due and overdue; `<=` today + 7 for the week). The daily brief and status briefing use this.
- **Complete.** `update` `{status: "done", completed_at: <now>}`.
- **Reschedule or edit.** `update` only the changed fields.
- **Delete** (closing a case, or a task entered in error): only after the user approves the list; `delete` each document, in one `batch`.
- Never write the dashboard's `cases/`, `follows/`, or `data/` documents from this skill; those belong to the case-dashboard skill and team mode.
- A scheduled run without `ArtifactData`, or a write refused for permissions: write nothing, and list the tasks that need adding or changing in the run's report.

## Set Up (setup, or when `page_url` is empty)

Tasks cannot be written until the dashboard exists, so a Task List firm builds the Case Dashboard first, even with no cases yet.

1. If protocols §11 already records a Case Dashboard URL, use it: confirm its stored `db` rules include the `tasks` rule (case-dashboard skill, Publishing; republish with the full declaration if not), and skip to step 3.
2. Otherwise build and publish the dashboard with the case-dashboard skill, with `{{TASK_APP}}` = `tasklist`. It may have zero cases (`const CASES = [];`).
3. Record the URL in `tasks.page_url` (firm settings), protocols §11 ("Case Dashboard URL"), and protocols §12, and tell the user the page is private until they share it.
4. Check it: one `ArtifactData` `list` of `tasks` (expect empty, unless tasks were moved in).
5. Team mode: the owner shares the dashboard with each team member as Contributor (Can edit for case managers), so everyone can add and check off tasks; Viewers can read only.

## Move Tasks from an Old Task List Page (one time, firms set up before v1.7.0)

Before v1.7.0 the tasks lived on a separate Task List page. To move them into the dashboard:

1. Rebuild the dashboard from the current template and republish it with the full `capabilities` declaration (case-dashboard skill), so the page shows tasks and the `tasks` rule is stored.
2. `ArtifactData` `list` every document in `tasks` on the old page (`url` = the old `tasks.page_url`), following `next` until the listing ends. Count them.
3. Write them to the dashboard (`url` = the Case Dashboard URL) with `batch` `set` operations, same document ids and fields, in batches the tool accepts. Then `list` `tasks` on the dashboard and confirm the count matches.
4. Set `tasks.page_url` to the dashboard URL in firm settings and in protocols §12.
5. Tell the user the old Task List page is retired; leave it in place (do not delete it) until the user has checked the dashboard, and let them delete it themselves.

## Moving Between Todoist and the Task List

Changing `tasks.app` does not move tasks. To switch, list the open tasks in the old system for the user, and add them to the new one only after the user confirms the list. Switching to or from `todoist` also means republishing the dashboard with the matching `capabilities` declaration (case-dashboard skill).
