---
name: close-case
description: Close a case that is over. Confirms the dismissal or judgment is final, handles protective-order document returns, drafts the termination-of-engagement letter, deletes future calendar events and open tasks (Todoist or the task list) after approval, turns off monitoring, updates the case index and dashboard, writes the closing entries, and moves the folder to zz_closed/. Use when a case has ended and needs to be closed out.
argument-hint: '<case short name and any special instructions>'
---

# Close Case Command

Run the **close-case** skill for the case below, following `_system/protocols.md` Section 19 Steps 1–7 in order.

**Case:** $ARGUMENTS

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before starting. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Only the acting manager closes a case: it moves the folder and removes calendar entries and tasks. Anyone else is told who manages the case. The case-index change goes to the firm queue unless the user is the firm-wide manager, and every follower removes the case from their own profile (the roster reports any who have not). Solo mode: no change.

## Steps

1. Load the case: `00-master-summary.md`, `06-deadlines-and-tasks.md`, `07-procedural-history.md`, `05-discovery-status.md`, `08-contacts.md`, `docket/`, `settlement/`, `engagement/`. If a "Closing" entry already exists in `06-deadlines-and-tasks.md`, resume from the last completed step and say so.
2. Step 1 — confirm the case is over. Show the table. If anything is open, stop and report; continue only on the attorney's instruction.
3. Step 2 — protective orders and produced documents. Record the requirements in `05-discovery-status.md`; draft the certification and the return-or-destroy request letter where the orders call for them. Pause before anything is destroyed or sent.
4. Step 3 — draft the termination-of-engagement letter from `Termination of Engagement Letter.dotx` into `correspondence/`. Pause; the attorney sends it.
5. Step 4 — list future calendar events, the case's open tasks (per `tasks.app`), and monitors; pause for approval before each deletion; then delete, archive the Todoist project (Todoist only), strike the file entries.
6. Step 5 — case index to Closed; rebuild the dashboard.
7. Step 6 — flag the website question; draft nothing.
8. Step 7 — final entries and the closing log; pause before the folder moves to `zz_closed/`; then move it and record the new path.
9. Report per the skill, ending with the letter's full Windows path in a code block.

Nothing is deleted, sent, or moved without the attorney's explicit approval at that step.
