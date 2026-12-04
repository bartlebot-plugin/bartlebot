---
name: catch-up-check
description: Start any of the user's scheduled tasks that missed their scheduled time because the computer was off or asleep, or whose last start failed, and rerun the morning run's document-system pass when today's log shows it was skipped. Reads the scheduled-task list and the table in _system/scheduled-task-prompts/README.md; writes no files and changes no task's settings. MANDATORY TRIGGERS — catch-up check, start missed runs, did my morning run run, rerun missed tasks, catch up my scheduled tasks. Also the prompt for the optional "Catch-up check" scheduled task that setup offers.
---

# Catch-Up Check

A scheduled task starts only when the computer is on at its scheduled time. This check, run a few times a day (setup suggests weekdays at mid-morning and early afternoon), starts any task that missed its time. It reads the scheduled-task list and two files in the BartleBot folder, and starts tasks. **It writes no files, changes no task's settings, and starts nothing else.** It is unattended: decide, report, and stop.

## Step 1: The Tasks to Check

1. **Now** is the current date and time in the firm's time zone (`calendars.time_zone` in `_system/firm-settings.md`); **today** is that date.
2. Read the table in `_system/scheduled-task-prompts/README.md`: each row names a task, its prompt file, and its schedule. Check every task in the table except this one and any row marked "no catch-up."
3. Load the scheduled-task tools (`list_triggers` and `fire_trigger` from the session's scheduling tools, through tool search if they are deferred). If they are not available, report that and stop. List the scheduled tasks (every page) and find each table row's task by name (or by the ID the row gives). If there is not exactly one enabled task by that name, skip it and say so.

## Step 2: Start Missed Tasks

A task's **last scheduled time** is the most recent time its own schedule (the cron expression the task list shows, in its time zone) named before now. For each task:

- **Leave it alone** if it is disabled (the user turned it off), or if it has fired since its last scheduled time (its `last_fired_at`, converted to the firm's time zone, is at or after that time): it has started and may still be running.
- **Start it** if it has not fired since its last scheduled time, or if its last run's status shows its start failed. Pass this text: "Started by the catch-up check at [time] because [the scheduled run] did not start" (or "failed to start").
- Start each task at most once per check.

## Step 3: Document-System Rerun

When the morning run is in the table and was not started in Step 2, and its `last_fired_at` is at least two hours before now, read today's lines in `_system/case-file-update-log.md`. If any says `skipped` for the document-system pass (a page that did not load, or a sign-in that needed the user), start the morning run once with the note "DMS rerun" (morning-run skill, "Special modes"). Skip this step, and say why, if the log cannot be read or today has no skipped line.

## Step 4: Report

One line per task: "started" or "left alone," with the reason (for example, "already started today at 6:15 a.m."), then the rerun decision. Notify the user only if a task could not be found or could not be started.
