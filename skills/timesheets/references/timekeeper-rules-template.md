# Timesheet rules — {Full Name} ({Initials})

One file per timekeeper who keeps standing rules for their time entries: `_system/timesheet-rules-<Initials>.md`. The timesheets skill reads it at the start of every run for that timekeeper, scheduled or by hand, and these rules override the skill's defaults where they differ ("Timekeeper Rules and Master Timesheets" in the skill). Delete any rule that does not apply. Date each rule when it is given and say who gave it.

## 1. Two groups of entries
- **Supported entries:** backed by something beyond received email: a sent email, a calendar event, a document the timekeeper modified in the firm's document system, a file written in the BartleBot folder, a completed task, or a chat with Claude in which the timekeeper worked on the matter (rule 7).
- **Received-only entries:** supported only by email the timekeeper received. Keep these in a separate table.

## 2. Where supported entries go
- **Master timesheet:** `{full path to the workbook}`, sheet **{sheet}**, table **{table}**. Fill only **{Date column}**, **{Matter column}** (must match the workbook's matter list), **{Description column}**, and **{Claude hours column}**. Find each column by its header, never by its letter. Leave the timekeeper's own hours column blank: not all of their time shows up in email or files.
- Never type in formula columns; a new row carries the same formulas as the rows above it.
- If the timekeeper already has a row for that matter and date with a blank description, fill that row instead of adding one.
- If the matter is not in the workbook's matter list, do not insert the entry: list it and ask which matter to use.
- **How to write:** {the safe write method for this workbook}. No backup copy unless the timekeeper asks for one. If the file is open on the timekeeper's computer, make the change in the spreadsheet's web editor through the browser instead of stopping.

## 3. Received-only entries are never inserted by default
Give them as a separate table with proposed hours and descriptions; the timekeeper says which to add.

## 4. No daily spreadsheet
Report the entries in chat (and in a scheduled run's message) for review; keep the tracking log.

## 5. No narratives about internal communications
Do not describe communications solely with the firm's own lawyers and staff or with co-counsel. Describe the work on the underlying subject matter instead ("Work on draft reply in support of motion to compel."). Communications with opposing counsel, experts, or the court may be named.

## 6. Matter mapping and exclusions
- {Matters that take a bracketed label, e.g. "[Label] " at the start of the description}
- {Recurring meetings never to propose time for}

## 7. Review our chats
Review the period's chats with Claude along with the other sources: list them with the past-chats tools for the period, read as much of each as the period's work needs, and count what the timekeeper asked for, reviewed, decided, or revised, and for which matter. Skip unattended scheduled runs and work the tracking log shows was already written up. Leave out work that only set up or maintained BartleBot itself.

## 8. Cover everything since the last run
Each run starts where the last one stopped ("Covered through" in the tracking log) and ends at midnight at the start of the run's day: never the current day, which is still under way. Date each entry to the day the work happened, and combine a matter's work only within one day. Entries for earlier days go into the master timesheet too, after rule 9's check.

## 9. Check for duplicates before inserting
Read every master-timesheet row from the day of the work through the day of the run, across all matters. A clear duplicate is not inserted and is listed; a possible duplicate is not inserted and is flagged under "Needs your resolution" beside the row it may repeat; anything else is inserted.

## 10. Weekly consolidation
On {day}, combine each matter's same-day rows into one row: sum the hours (the Claude hours column, and the timekeeper's own hours where a row has them) and join the descriptions. Bracket-labeled entries (rule 6) stay separate. Propose the merges and make them only after the timekeeper agrees in the session.
