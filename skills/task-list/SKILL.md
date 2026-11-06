---
name: task-list
description: The built-in Task List — a private claude.ai page that holds the firm's case tasks for firms that do not use Todoist (firm settings set tasks.app to tasklist). Creates the page, and adds, finds, completes, reschedules, and deletes tasks in its database for every other skill. MANDATORY TRIGGERS — task list, my tasks, add a task, add tasks, to-do, todo, to do list, what's due, mark done, complete the task, reschedule the task, build the task list, set up the task list. Read it before any skill creates or changes a task while firm-settings.md sets tasks.app to tasklist.
---

# Task List

For firms that chose the built-in task list instead of Todoist in setup (`tasks.app: tasklist` in `_system/firm-settings.md`). The page lives on claude.ai and keeps each task as a document in the page's database. People check tasks off, add, and edit them on the page; Claude reads and writes the same documents with the `ArtifactData` tool. Everything else in protocols §12 (confirmation table, priorities, one list per case, no tasks for the opposing side's deadlines) applies unchanged.

What the page does not do: send reminders or phone notifications. The daily brief is what surfaces tasks that are due. Task titles are stored on claude.ai, so keep them short and factual (case folder name, the action, the deadline), never privileged detail; put detail in the case files.

## Settings

```
tasks:
  app: tasklist
  page_url: "https://claude.ai/artifact/…"   # written by setup when the page is created
```

The page URL is also recorded in protocols §12. If `page_url` is empty, run "Create the page" below before writing any task.

## Task Documents

Collection `tasks`, one document per task. Document id: `<Case-Folder>--<YYYYMMDD>-<short-slug>` for tasks Claude creates (`_firm--…` for firm tasks); the page mints its own ids.

| Field | Value |
|---|---|
| `title` | The action, with the deadline where one drives it: "Draft opposition to motion to dismiss — due June 8, 2026" |
| `case` | The case folder name (`Smith-v-Acme`), or `""` for a firm task |
| `due` | `YYYY-MM-DD`, or `""` |
| `due_time` | `HH:MM` (24-hour) or `""` |
| `priority` | 1–4, as protocols §12 (2 is the default) |
| `parent` | The parent task's id for a subtask, else `""` |
| `assignee` | Initials, or `""` |
| `notes` | Short plain text; cite the source document, not its contents |
| `status` | `open` or `done` |
| `created_at`, `completed_at` | ISO timestamps (`completed_at` `""` while open) |
| `created_by` | Initials of the user whose session wrote it |
| `source` | The document or email the task came from (path or message subject), or `""` |

Dates are local calendar dates as strings. Never convert them through UTC.

## Operations

Load `ArtifactData` with ToolSearch the first time. Every call uses `url` = `tasks.page_url`.

- **Duplicate check, then create.** Query `tasks` for `case == <Case-Folder>` and `status == open`; if an open task already describes the same action, report it instead of adding another. After the user confirms the §12 table, write the new tasks in one `batch` of `set` operations.
- **Find.** `query` with `where` filters: by `case`, by `status`, and by `due` (`<=` today for due and overdue; `<=` today + 7 for the week). The daily brief and status briefing use this.
- **Complete.** `update` `{status: "done", completed_at: <now>}`.
- **Reschedule or edit.** `update` only the changed fields.
- **Delete** (closing a case, or a task entered in error): only after the user approves the list; `delete` each document, in one `batch`.
- A scheduled run without `ArtifactData`, or a write refused for permissions: write nothing, and list the tasks that need adding or changing in the run's report.

## Create the Page (setup, or when `page_url` is empty)

1. Read `task-list-template.html` in this skill's folder. Replace `{{FIRM_NAME}}` with `firm.name` from firm settings. Save the result to a scratch file.
2. Publish it with the Artifact tool: `action: "publish"`, the scratch file, `icon: "checklist"`, `description: "Case tasks for <firm>, kept in this page's database."`, and `capabilities: {"db": {}}`. Leave `capabilities` out on later republishes so the stored declaration carries forward.
3. Record the returned URL in `tasks.page_url` (firm settings) and in protocols §12, and tell the user the page is private until they share it.
4. Check it: one `ArtifactData` `list` of `tasks` (expect empty).
5. Team mode: the owner shares the page with each team member as Contributor (or Can edit), so everyone can check tasks off; Viewers can read only.

Republish only when the template changes; tasks live in the database and survive republishing.

## Moving Between Todoist and the Task List

Changing `tasks.app` does not move tasks. To switch, list the open tasks in the old system for the user, and add them to the new one only after the user confirms the list.
