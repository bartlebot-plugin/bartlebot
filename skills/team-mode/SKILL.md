---
name: team-mode
description: The rules for several lawyers sharing one BartleBot folder — case managers, backups, subscribers, the suggestion queue, chat intake, and coverage while a manager is away. MANDATORY TRIGGERS — team mode, who manages, case manager, backup manager, subscriber, my cases, follow a case, stop following, queue, suggestion queue, flagged items, I'm out until, I'll be away, mark me away, cover for, take over a case, roster, case roster, join the team, private inbox, BartleBot Inbox, my inbox. Read it before any skill writes a shared file while firm-settings.md sets team.mode to team, and whenever a user asks to change their roles, mark themselves away, or take over a case.
---

# Team Mode

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

Several lawyers, each on their own Claude account, share one BartleBot folder. **Every shared file has exactly one writer**: for a case, its acting manager; for firm-wide files, the firm-wide manager. Everyone else proposes changes through a queue, so no two people's Claude ever overwrites the same file.

**Solo mode** (`team.mode: solo` in `_system/firm-settings.md`, or no `team:` key) is unchanged: one user writes everything, and nothing in this skill applies except the optional profile that holds daily-brief settings.

## The Script

`python3 -I -B "<BartleBot folder>/_system/scripts/team.py" <command> "<BartleBot folder>" …` (the plugin copy is `skills/team-mode/scripts/team.py`; setup copies it to `_system/scripts/`). Use the signed-in account email as `--email`.

| Command | Use |
|---|---|
| `mode` | solo or team |
| `role --email E --case <Case-Folder>` | Before any write: the user's role, the acting manager, and `can_write`. `--case _firm` for firm-wide files. |
| `whoami --email E` | The user's profile; exit 2 means no profile, so run setup in join mode before writing anything. |
| `followed --email E` | Cases the user follows (solo mode: every active case). |
| `managed --email E` | Cases the user acts for today, and whether they process the firm queue. |
| `queue-name --case C --initials I --type T --slug S` | Path and timestamp for a new queue file. |
| `queue-list`, `queue-move`, `stale`, `deciders`, `ignore-problem`, `fingerprint` | Used by `/manage-cases`. `queue-move --to applied`, `flagged`, or `ignored`. |
| `intake-mark --sha D --name N --initials I [--case C]`, `intake-done --sha D --dest P` | Intake duplicate markers. |
| `roster [--write]`, `problems [--json]` | Generated roster; double claims, unmanaged cases, sync conflicts, failed runs. `problems` leaves out any problem a manager ignored for good (`_system/manager-runs/ignored-problems.md`). |
| `dashboard-follows` | Each user's followed cases, keyed by the SHA-256 of their email, for the shared dashboard's `follows/` documents. |

## Roles

Each lawyer's profile, `_system/users/<Initials>.md` (`references/profile-template.md`), lists the cases they follow and a role for each. Only that lawyer's Claude writes that file. `_system/case-roster.md` is generated from the profiles (`team.py roster --write`); never edit it by hand, and never rely on it for permissions — `team.py role` reads the profiles directly.

| Item | Acting manager | Everyone else |
|---|---|---|
| Case files `00`–`08` | Writes directly | Queues a suggestion |
| Filing a document into `docket/`, `discovery/`, `correspondence/`, etc. | Files it | Queues it (`file-document`); never files it |
| Shared calendar deadlines and events; tasks in the case's list (protocols §12) | Writes after the duplicate check | Writes after the duplicate check, then queues a `NOTICE` |
| New drafts in `drafts/`, `correspondence/`, `legal-research/`, `work-product/` | Creates | Creates (a new file never conflicts) |
| An existing Word draft someone else is working on | Ask first; take the Dropbox (or SharePoint) lock | Same |
| Firm-wide files: `_system/case-index.md`, `protocols.md`, the firm `CLAUDE.md`, `_system/templates/`, `_system/intake-checklists/`, `firm-settings.md` | Firm-wide manager writes; others queue to `_system/_queue/` | Queue to `_system/_queue/` |
| Own profile | Writes | Writes |

- **Acting manager.** The case's manager, unless the manager's `away_until` date is today or later, in which case the backup acts. A backup also acts while an agreed coverage entry in the backup's own profile is current.
- **Not followed.** A case missing from a user's profile is readable and researchable as usual; writes go through its queue, as for a subscriber, and the user is not added to the case.
- **Double claim.** If two profiles claim the same case as manager, `team.py role` returns `can_write: false` for both. Queue the change and tell the user to settle it with the other person.
- **Unmanaged case.** No one can write its case files. Queue the change, and say the case needs a manager (setup, edit mode).

## Before Any Write (every skill)

1. `team.py mode`. Solo: proceed as the skill says.
2. Team: `team.py role --email <signed-in email> --case <Case-Folder>` (or `_firm`). Exit 2: stop and run setup in join mode.
3. `can_write: true`: write as the skill says.
4. `can_write: false`: put each change in the queue (below) instead, then tell the user in one line per item what was queued and who will apply it (`acting_manager`). Keep reading, drafting, and researching normally.

## Queue a Change

One suggestion per file. Never edit a queue file after creating it; a correction is a new file.

1. `team.py queue-name --case <Case-Folder> --initials <me> --type <type> --slug "<few words>"` returns the path and `suggested_at`.
2. Write the file:

```
---
suggested_by: {Name} ({Initials})
suggested_at: {from queue-name}
type: chronology | procedural-history | discovery-status | witness | legal-issue | contacts | deadline-file-entry | file-document | master-summary | claims | case-index | protocols | template | other | NOTICE
target_file: 02-chronology.md
source: docket/2026-10-20_Defs-Rog-Responses.pdf, p. 4
---

## Proposed change
{The exact text to add or replace, written as it should appear in the target file, with the row or heading it goes under. For a replacement, quote the current text first.}

## Why
{One or two sentences.}
```

- **`file-document`:** copy the document into the queue folder beside the suggestion, named as it should be filed; `target_file` is the proposed destination (`docket/2026-10-20_Order_Granting-Leave.pdf`), and the body lists every case-file update the filing would make, each written out as for any other suggestion.
- **`NOTICE`:** after a direct calendar or task write. Record what was added, the calendar or task list (Todoist project, or the Task List), the date, and the event or task ID (Todoist task ID or Task List document id). A notice needs no action unless the manager disagrees.
- **Source:** cite a document in the case folder (or the queued document) for every fact. An unsourced item will be flagged, not applied.

**Queue folders.** Each queue (`[Case]/_queue/`, and `_system/_queue/` for firm-wide files) has three subfolders, written only by the manager run: `_applied/` (done), `_flagged/` (waiting for the manager's decision), and `_ignored/` (the manager chose Ignore; nothing was changed, and the item is never raised again).

**Who decides.** A flagged item is decided by the case's acting manager (a firm-wide item, by the firm-wide manager), on the Decisions page or in a live `/manage-cases review flagged` session: Approve, Modify, Postpone, or Ignore (manage-cases skill). An approval recorded on the page by the acting manager is the manager's decision, and the next manager run carries it out, a scheduled run included. No one else's answer is carried out.

**Your own suggestions.** When a user starts work on a case, look in its `_queue/_flagged/` and `_queue/_ignored/` for suggestions that user made. Report once, in a line each, any that carries a "Manager decision" the user has not been told about: ignored (with the date and the manager's initials) or still waiting.

## Calendar and Task Duplicate Check (everyone)

Before creating a deadline or event, search the target calendar for events on the same date carrying the case's nickname. If one describes the same deadline, do not create a second; report the existing event. Do the same for open tasks in the case's list: Todoist, the case's project; Task List, the task-list skill's duplicate check (`case` and `status` open); `none`, nothing to check. When unsure whether two entries describe the same deadline, ask the user. Then follow protocols §11–§12 as usual.

## Intake (team mode)

Documents come in two ways, and both are handled only by the user's own session, so no two people's Claude ever process the same file:

- **The user's private inbox.** A folder outside the shared BartleBot folder, in the user's own (unshared) Dropbox or OneDrive space or on their computer, named `BartleBot Inbox` by default. Its full path is `inbox_folder` in the user's profile, and it is connected in Cowork beside the BartleBot folder. No one else can see it, so no one else can drop files into it. The user adds a **Send to > BartleBot Inbox** shortcut so filing a document is right-click, Send to.
- **Chat attachments** ("file this," or `/process-inbox` with attachments), for documents that arrive by email.

For each document:

1. **Claim it first.** Compute the document's SHA-256 (`team.py sha256 <file>` for a file in the private inbox; `sha256sum <file>` for a chat attachment in the session workspace), then run `team.py intake-mark --sha <digest> --name "<file name>" --initials <me> --case <Case-Folder>` before saving, filing, queuing, or calendaring anything. `SEEN` (exit 3): report "already handled by [initials] on [date]," move an inbox copy to the inbox's `_processed/`, and stop for that document. `CLAIMED`: continue; when the document is filed or queued, record where with `team.py intake-done --sha <digest> --dest <path>`.
2. **Identify the case** as usual. If it cannot be identified, ask; leave an inbox file where it is until the user answers.
3. **Acting manager:** file and update as `/process-inbox` says. **Anyone else:** queue a `file-document` suggestion. Deadlines in the document are still calendared now, under the duplicate check, with a NOTICE.
4. **Afterward:** move the original from the private inbox to `_processed/` inside that same inbox.

**No private inbox connected:** if `inbox_folder` is empty, or that folder is not among the session's connected folders, say so, take chat attachments only, and point the user to setup ("Private inbox") to finish it.

**The shared `_inbox/`** is not used in team mode. If files appear there anyway, only the firm-wide manager (or the firm-wide backup while the manager is away) processes them, with the same claim-and-route steps, and the report reminds whoever left them to use their private inbox.

## Backup and Coverage

- **Going away.** "I'm out until November 20" → set `away_until: 2026-11-20` in the user's own profile, confirm which backups will act (`team.py roster`), and tell the user. Clear it when they say they are back.
- **48 hours.** A backup's `/manage-cases` run reports queue items in their backed-up cases that are more than 48 hours old. It applies nothing. It asks whether the backup will cover.
- **Taking over by agreement only.** If the backup says yes in a live session, add a row to the Coverage table in the backup's own profile (case, covering for, until, agreed date) and rebuild the roster. Never take over automatically, and never edit another person's profile.

## Changing Roles

Setup's edit mode (`/setup`) changes only the current user's profile, then rebuilds the roster. A user may claim manager only on an unmanaged case and backup only where none is named; otherwise offer subscriber, or ask the current holder to step down in their own profile.
