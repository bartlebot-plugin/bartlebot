---
# One file per user: <BartleBot folder>/_system/users/<Initials>.md. Only this user's Claude writes it.
name: "{Full Name}"
initials: "{Initials}"
email: "{Claude account email}"        # how Claude knows who is signed in
calendar_provider: google               # google | outlook
email_provider: gmail                   # gmail | outlook
firm_role: none                         # firm-manager | firm-backup | none
away_until: ""                          # YYYY-MM-DD while away; the backup acts until then
run_cadence: manual                     # manual | daily | weekly (day)
email_folders: [Inbox]                  # e.g. [Action, Tomorrow, Next Week, Pending]
email_lookback_days: 7                  # inbox users; folder users are scanned in full
email_repeat_control: log               # log | sent-items
email_scan_folders: []                  # optional: folders for the email scan only; empty means email_folders
morning_run_apply_case_files: false     # true: the scheduled morning run applies routine case-file updates, email finds included, for cases this user
                                        # acts for (morning-run skill, Step 6). Calendar entries and tasks always wait for approval. Only the user sets this.
inbox_folder: ""                        # team mode: this user's private inbox, full path on their computer (setup, "Private inbox")
---

# Cases I Follow

Cases not listed here are not followed: still readable, but left out of this user's brief and dashboard.
Roles: manager (one per case), backup (one per case), subscriber.

| Case | Role |
|------|------|
| {Case-Folder} | {manager / backup / subscriber} |

# Coverage

Agreed temporary takeovers (team-mode skill, "Backup and coverage"). Written only after the backup agrees in a live session.

| Case | Covering for | Until | Agreed |
|------|--------------|-------|--------|
