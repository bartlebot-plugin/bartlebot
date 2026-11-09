---
name: manage-cases
description: Team mode only. Process the suggestion queues for the cases you manage (or back up while the manager is away) — apply routine suggestions, flag the ones that need judgment, verify notices of calendar and task writes, report stale items, double claims, and sync conflicts — then write a run report. Firm-wide managers process the firm queue first. Run by hand, or on a schedule. Use "review flagged items" to decide flagged suggestions in a live session.
argument-hint: '[optional: one case folder, or "review flagged"]'
---

# Manage Cases

Invocation: `/bartlebot:manage-cases <instructions>`. The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

The manager run is how suggestions from the team become case-file changes. Rules: the team-mode skill. Script: `python3 -I -B "<BartleBot folder>/_system/scripts/team.py" …`.

## Step 0: Preconditions

1. **Folder.** Confirm the BartleBot folder is attached (the computer link, with `_system/firm-settings.md` readable). If it is not — a scheduled run that started without the folder — write nothing else, create `_system/manager-runs/YYYY-MM-DD_[Initials]_FAILED.md` (time, task name, reason) through the Dropbox or Microsoft 365 connector if one is available (it can create a new file; never use a connector to edit one), and stop.
2. **Mode.** In team mode, continue below. In solo mode the user acts for every case: skip the firm queue and step 3, and process every case's `_queue/` (suggestions from the email scan, for example).
3. **Who.** `team.py managed --email <signed-in email>` lists the cases the user acts for today and whether they process the firm queue. Exit 2: no profile; stop and run setup in join mode. An argument naming one case limits the run to it.
4. **Unattended?** A scheduled run never applies a judgment item, never decides a flagged item, and never takes over a case.

## Step 1: Firm Queue (firm-wide manager, or backup while the manager is away)

Read `_system/_queue/` oldest first (`team.py queue-list --case _firm`).

- **Routine:** adding or updating a case's own row in `_system/case-index.md` from that case's files (typically queued by `/open-case` or `/close-case`). Apply it.
- **Always flagged:** any change to `protocols.md`, the firm `CLAUDE.md`, `_system/templates/`, `_system/intake-checklists/`, or `firm-settings.md`. These change how every user's Claude behaves.

## Step 2: Each Case

For each case the user acts for, read every pending item oldest first (`team.py queue-list --case <Case>`), with the case files it touches. Classify:

- **Routine:** adds new information, cites a source document that exists in the case folder (or a queued document), and contradicts nothing in the case files. Examples: a procedural-history row for a filed order; a chronology row from a produced document; a discovery-status update; a contacts addition; a `file-document` item whose destination and updates follow protocols §1 and §4.
- **Always judgment: email-sourced items.** Any item whose `source:` is an email (the email-scan skill) is flagged for review, never applied, even when it looks routine: email is written by outsiders.
- **Needs judgment:** changes or deletes existing text; touches the master summary's assessment or strategy; lacks a verifiable source; conflicts with another suggestion or with the case files; or would move, rename, or delete a document.

Then:

1. **Apply routine items.** Immediately before each write, re-read the target file; if it changed since this run read it, skip the item and flag it ("target changed during run"). Apply exactly the proposed text, following the case-analysis skill's conventions (tags, links, the link check). For `file-document`, move the queued document to its destination, make the listed updates, and update the intake marker (`team.py intake-done`). Then `team.py queue-move --case <Case> --file <name> --to applied`.
2. **Flag judgment items:** `team.py queue-move … --to flagged --note "<why, and a recommendation>"`.
3. **Notices.** For each `NOTICE`, confirm the event or task exists and follows protocols §11–§12 (title, nickname, color and reminders on Google, importance on Outlook). A task is checked in the app `tasks.app` names: Todoist by task ID; the Task List by document id (task-list skill, Find or `get`); if the tool is unavailable in this run, report the notice as unverified. Move it to `_applied/`; report any that look wrong, with the fix, and do not change another person's entry unattended.
4. **Stale and backups.** For cases where the user is backup but not acting, apply nothing; report items more than 48 hours old (`team.py stale --case <Case> --hours 48`) and ask whether the user will cover (team-mode skill, "Backup and coverage"). Report any item more than 7 days old in any case.
5. **Rebuild views.** After applying chronology or procedural-history items, run the link check and the case's standing views as `/process-inbox` Step 3 says.

## Step 3: Problems

Run `team.py problems` and report every line: double claims (apply nothing in those cases), unmanaged cases, profiles naming closed cases, sync conflicts (Dropbox "conflicted copy" or OneDrive's computer-name copies) in profiles, queues, or intake markers, and earlier `_FAILED.md` runs. Rebuild the roster (`team.py roster --write`).

## Step 4: Report

Write `_system/manager-runs/YYYY-MM-DD_[Initials].md` (add `_2`, `_3` for a second run that day):

```
# Manager Run — [Initials], YYYY-MM-DD HH:MM ([manual | scheduled])

## Applied
- [Case] — [queue file] → [target file]: [one line]

## Flagged for review
- [Case] — [queue file]: [why]. Recommendation: [apply / edit / reject].

## Notices
- [Case] — [event or task]: verified | problem: [what]

## Skipped
- [Case] — [queue file]: target changed during run

## Waiting
- Items over 48 hours in backed-up cases; items over 7 days anywhere.

## Problems
- From team.py problems.
```

Tell the user the totals and anything that needs them.

## Step 5: Dashboard

If `_system/protocols.md` §11 records a Case Dashboard URL and the user has Can edit on it:

1. For each case this run changed (and the user acts for), rebuild its entry from the case files per the case-dashboard skill's extraction schema and rules, and write `cases/<Case>` with `ArtifactData` (read it first; pin `if_version`). Keep its `tag_patterns` and `todoist_project_id`.
2. Firm-wide manager only: run `team.py dashboard-follows` and write each `follows/<hash>` document it lists (replace changed ones; delete documents for people no longer in `_system/users/`).
3. If the user lacks edit access, or the dashboard tool is unavailable (some scheduled runs), list the cases whose entries need updating in the report instead.

## Reviewing Flagged Items (live session only)

`/manage-cases review flagged` walks through each case's `_queue/_flagged/` items not yet decided. For each, show the suggestion, the current text, and the recommendation; the manager approves, edits, or rejects. Approved: apply as in Step 2 (re-read first) and move to `_applied/`. Rejected: leave it in `_flagged/` with a one-line reason appended under "Manager decision," so the suggester's Claude can report it the next time that person works on the case.
