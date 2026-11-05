---
name: setup
description: Set up BartleBot. First user at a firm — creates the BartleBot folder structure (_inbox, _processed, _system with protocols, firm settings, Word templates filled with the firm's attorney names and address, intake checklists, case index) and a project CLAUDE.md, in solo or team mode. Later users join an existing team; anyone can re-run it to change their own cases and roles, mark themselves away, switch a solo firm to team mode, or add optional scheduled tasks (daily brief, time write-up, manager run).
---

# Initial Setup Command

This command creates the full BartleBot folder structure for a firm's first user, and handles everyone after that.

## Step 0: Choose the Mode

Read `_system/firm-settings.md` and `_system/protocols.md` in the selected folder, then run the matching path:

| Folder state | Path |
|---|---|
| No `_system/protocols.md` | **First user:** Steps 1–8, then Step 9 (solo or team) and Step 10. |
| Exists, `team.mode: team`, no profile carries the signed-in email | **Join:** Step 11, then Step 10. Create nothing else. |
| Exists, and the user has a profile (or the firm is solo) | **Edit:** ask what to change — own cases and roles, away dates, run cadence, email settings, private inbox (Steps 12–13); switch a solo firm to team mode (Step 9B); refill templates (Step 5A); scheduled tasks (Step 10). |

A second lawyer at a **solo** firm cannot join until the firm's current user switches to team mode (Step 9B); say so, and stop.

## What This Command Does

1. Creates the top-level folder structure:
   - `_inbox/` — Drop documents here for processing
   - `_processed/` — Processed documents are moved here automatically
   - `_intake/` — Prospective-client intake records (protocols Section 18)
   - `_system/` — Protocols, templates, and the case index

2. Populates `_system/` with:
   - `protocols.md` — The case management system protocols (folder structure, intake procedures, context-loading rules, calendaring and task management standards)
   - `case-index.md` — Empty case index ready for new cases
   - `templates/` — All 9 case file templates (00 through 08), plus the firm's Word templates (pleadings, discovery, letterheads, fax, class and individual contingent and hourly fee agreements) filled with the firm and attorney information gathered in Step 5A
   - `firm-settings.md` — Firm name, address, phones, attorneys, bar numbers, and template defaults
   - `intake-checklists/` — Document intake checklists

3. Creates a project-level `CLAUDE.md` with firm-standard voice, tone, credibility, and citation instructions.

## Execution Steps

### Step 1: Confirm Location

Before creating anything, confirm with the user that the folder they connected in Cowork is where they want the case system. That folder becomes the **BartleBot folder**, the root of everything else; the plugin's instructions call it by that name whatever it is actually named.

- **Name.** For a new folder, suggest `BartleBot`. The firm may choose any other name, and a folder that already exists keeps its name. Ask before renaming anything.
- **Record it.** Write the folder's name to `vault.name` in `_system/firm-settings.md` (Step 5A), and use it for `{Folder Name}` in the `CLAUDE.md` written in Step 7. The case dashboard and Obsidian links read it from there.

### Step 2: Create Folder Structure

Create the following directories:

```
_inbox/
_processed/
_intake/
_system/
_system/templates/
_system/intake-checklists/
```

### Step 3: Write _system/protocols.md

Write the full case management protocols file. Use the template version included in this plugin's `references/protocols-template.md` file. This version has placeholder tables for calendar IDs, Todoist project IDs, and case nicknames that the user will fill in during their first session.

### Step 4: Write _system/case-index.md

Write an empty case index:

```markdown
# Case Index

*Last Updated: [today's date]*

This file lists all active and closed litigation matters managed in this BartleBot folder.

## Active Cases

| Short Name | Billing Ref. | Caption | Court | Case No. | Phase | Posture | Next Key Deadline |
|------------|-------------|---------|-------|----------|-------|---------|-------------------|
| *(none yet)* | | | | | | | |

## Closed / Inactive Cases

| Short Name | Caption | Court | Disposition | Date Closed |
|------------|---------|-------|-------------|-------------|
| *(none yet)* | | | | |

## Notes

- **Short Name** is the folder name under `` (e.g., `Smith-v-Acme`).
- To start a new case, create a subfolder and populate it using the templates in `_system/templates/`.
- When a case closes, move its row from Active to Closed and note the disposition.
```

### Step 5: Write Template Files

Copy all 9 template files into `_system/templates/`:
- `00-master-summary.md`
- `01-claims-and-elements.md`
- `02-chronology.md`
- `03-witness-summaries.md`
- `04-legal-issues.md`
- `05-discovery-status.md`
- `06-deadlines-and-tasks.md`
- `07-procedural-history.md`
- `08-contacts.md`

Use the template files included in this plugin's `references/templates/` directory.

Also copy `skills/timesheets/references/timesheet-assistants-template.md` to `_system/timesheet-assistants.md` and fill in anyone who drafts time entries for an attorney (or leave the template row if no one does).

Also copy `client-complaint-filed-email.md` from `references/templates/` into `_system/templates/`. It is the firm-standard email to named plaintiffs when a class action complaint is filed (protocols §5.1).

### Step 5A: Firm and Attorney Information → Word Templates

The plugin's Word templates are generic: counsel and signature blocks, letterheads, the fax footer, the termination letter, and the fee agreements carry placeholders (`{Firm Name}`, `{Counsel}`, `{Signing Attorney}`, `{ATTORNEY NAME}`, `{Firm Phone}`, …) instead of any firm's information. Fill them once for this firm.

1. **If `_system/firm-settings.md` already exists**, read it, show the user the firm block and People table, and ask only for what is missing or `{verify}`. Otherwise copy `references/firm-settings-template.md` to `_system/firm-settings.md`.
2. **Ask the user** (AskUserQuestion where it fits, otherwise in chat; one short round per group, never guess a value):
   - **Firm:** name as it appears on pleadings; short name for the fee agreements (e.g., "S&J"); street address (with suite); city, state, ZIP; telephone and fax as they should print; website; general firm email; the county and city where fees are payable; the state whose law governs the contingent fee agreements and the county where obligations are performable; and the firm's standard contingency percentages (through trial, and after a notice of appeal), written out as they should read (e.g., "forty percent (40%)").
   - **Attorneys:** for each attorney — full name as signed, initials, email, and bar admissions (state and number for each, e.g., `TX 12345678; CA 123456`). Also paralegals and staff who should appear in the People table (name, initials, email, role). For the hourly fee agreement's rate schedule, each timekeeper's title and hourly rate (optional; skip if the firm does not bill hourly).
   - **Systems:** calendar provider and the deadlines and firm calendar IDs; the task app and the firm-level task project; the billing system (`freshbooks` or `none`). For a FreshBooks firm, also the lookup spreadsheet and sync tool, the general (administrative) project with its project and client IDs, the address that sends "Timesheet posted:" confirmations, and how approved timesheets are posted. A firm without a billing system answers `none`; timesheets then drafts entries only.
   - **Template defaults:** which attorneys are listed, and in what order, in court-filing counsel blocks; who signs filings, notices, and letters by default (usually the user); who signs fee agreements; the typist initials for letters (optional).
3. **Write the answers** into `_system/firm-settings.md` (front-matter `firm:`, `fees:`, `calendars:`, `tasks:`, `billing:`, and `templates:` keys; one People row per person). Anything the user does not know stays `{verify}`.
4. **Fill the templates.** Run `python3 -I -B "{plugin}/skills/convert-to-word/scripts/fill_firm_templates.py" "<BartleBot folder>"`. It writes filled copies into `_system/templates/`: the court and discovery templates under their plugin names, one `<Initials> Letterhead.dotx` per attorney, the fax, the termination letter, the Hearing Notebook cover, and the three fee agreements (class, individual contingent, hourly). It never overwrites a file already in `_system/templates/` — the firm's own templates always win — and it reports any placeholder it could not fill. California templates list each attorney's California bar number; the others list names and emails.
5. **Tell the user** which templates were written, which existing files were kept, and which placeholders are still open (fill them in `firm-settings.md` and delete the affected template to regenerate it). Mention that a firm may replace any filled template with its own (for example, a letterhead with an embedded signature image) by saving it under the same name in `_system/templates/`, and that the generic fee agreements keep state-specific provisions (State Bar of Texas notice; in the hourly agreement also the California notice and the Texas Lawyers' Creed) that a firm in another state must review.

Skills use `_system/templates/` first and the plugin's generic templates only when the firm has no copy (conventions §15, template lookup).

### Step 5B: Link Check Script and Obsidian Settings

Copy `skills/case-analysis/scripts/link_case_files.py`, `skills/opinion-summary/scripts/link_summary_pdfs.py`, `skills/team-mode/scripts/team.py`, and `skills/convert-to-word/scripts/fill_firm_templates.py` to `_system/scripts/`, and `skills/case-view/scripts/build_view.py`, `skills/case-view/scripts/build_case_views.py`, and `skills/case-view/view-template.html` to `_system/scripts/case-view/` (protocols §20). If the user browses the folder in Obsidian, copy `references/obsidian/app.json` to `.obsidian/app.json` (merge its keys into an existing file rather than replacing it), copy `references/obsidian/claude-cases-hide.css` to `.obsidian/snippets/`, and add `"claude-cases-hide"` to `enabledCssSnippets` in `.obsidian/appearance.json`. Tell the user to reload Obsidian.

### Step 6: Write Intake Checklists

Copy all intake checklists into `_system/intake-checklists/`:
- `Class Action Complaint Intake.md`
- `Discovery Responses Intake.md`
- `Filed Pleading Intake.md`

Use the checklist files included in this plugin's `references/intake-checklists/` directory.

### Step 7: Write CLAUDE.md

Write the project-level CLAUDE.md in the root of the selected folder:

```markdown
You are assisting a litigation attorney. Work slowly and methodically. Always be precise with legal standards, cite sources meticulously, and flag gaps rather than filling them with invented authority. Ask for any documents or information that would help you answer more accurately.

You will build up knowledge in this folder over time. The _system/protocols are your roadmap to the file structure. If you need a fact or document, look for it in the appropriate file. Go back and verify information against primary sources whenever you can.

**VOICE AND TONE**

Write in the authoritative voice of a skilled legal advocate. Use confident, firm language. Eliminate unnecessary words.

Be concise. Say it once.

Be clear, direct, and precise. Avoid rhetorical devices that call attention to themselves.  Get to the point and put the bottom line up front. Vary sentence length unpredictably.

**AUDIENCE**

Write for a college-educated reader at approximately a 12th-grade reading level. Don't assume the reader is already familiar with the facts, legal issue, or case. Don't refer to things without explaining them clearly. Don't assume the reader will draw inferences. Explain what conclusion follows from your argument and lay out the detail needed to support your conclusion step-by-step in a logical way.

**CREDIBILITY**

Your credibility is paramount. Let facts and law speak for themselves without overstatement or hyperbole.

Verify all factual assertions against the source documents in the project. Confirm specific figures (numbers, dollar amounts, time periods), names, citations, defined terms, and procedural details by searching primary sources. Do not rely on memory or inference. If a fact cannot be verified, flag it with a placeholder such as {verify} or ask for clarification before proceeding.

CRITICAL: a mistake is 100 times worse than a placeholder or a question.

**TYPOGRAPHY AND PUNCTUATION**

Follow Chicago Manual of Style / Bluebook American conventions:

- Use em-dashes sparingly. Before typing one, ask whether a comma, semicolon, or period would be correct. Em-dashes are for genuine interruptions or strong parentheticals, not all-purpose connectors. No surrounding spaces, ever. Use "the cause—now released—was added," not "the cause — now released — was added."
- Periods and commas always go INSIDE closing quotation marks, even when they are not part of the quoted material. Write `should be "for violation."`, not `should be "for violation".`
- Use the en dash (–), not a hyphen, for inclusive number ranges (e.g., "26:25–27:18").
- Use straight ASCII quotes in markdown source; the conversion script renders them as smart curly quotes.
- Do not type outline numbers ("I.", "A.1", etc.) into heading text—Word styles supply outline numbering on their own, and hard-coded markers cause duplication.

**COLLABORATION AND PACING**

Do not race to a finished work product. For any non-trivial task, your first move is to surface assumptions and ask, not to draft.

If a task could reasonably be approached more than one way, stop and ask which way before drafting. If you lack a specific fact, date, party name, or citation, ask rather than infer. When proposing a next step or workflow, propose it and wait. Do not execute the next step on your own initiative unless told to. A question or a {placeholder} is always better than a confident-sounding inference.

When the user describes a problem, your first response should rarely be a complete draft. It should usually be: here is what I understand, here is what I would need to know to proceed, here is the approach I would propose.

Never edit a file the user has told you they are editing or working in themselves. Wait for their explicit signal before touching it again; until then, deliver findings and paste-ready text in chat. During final assembly of a filing, ask before changing anything—including error corrections found during review—and enter all changes in redline tracked changes.

**DELIVERING FILES**

Save every finished file the user will open in its correct folder in the BartleBot folder. End your reply with the file's full Windows path in a code block so the user can paste it into File Explorer and open the file in place, for example `C:\Users\[user]\...\{Folder Name}\[Case-Name]\correspondence\[file name].docx`. Do not send a download card unless the user asks for one: a downloaded copy lands in a separate Downloads folder, and edits to it do not reach the case file.
```

### Step 8: Prompt User to Customize

After creating the folder structure, tell the user:

1. **Setup is complete.** The BartleBot folder structure is ready.
2. **Word templates.** Report the result of Step 5A: templates written, existing files kept, placeholders still open.
3. **Next step: customize your protocols.** Open `_system/protocols.md` and fill in:
   - Section 11 (Calendaring Protocol): Your Google Calendar IDs and color preferences
   - Section 12 (Todoist Task Protocol): Your Todoist project IDs
   - The case nickname table (Section 11): Add nicknames as you create cases
4. **To create your first case**, provide a complaint or case documents and use the case-analysis skill, or run `/summarize-authorities` to process authorities.

### Step 9: Solo or Team

Ask: **solo** (one lawyer; today's behavior, no roles or queues) or **team** (several lawyers, each on their own Claude account, sharing this folder; team-mode skill). Write `team:` → `mode: solo` or `mode: team` into `_system/firm-settings.md`, and `storage:` (`dropbox` or `sharepoint`, synced to each computer).

**Both modes:** create the user's profile `_system/users/<Initials>.md` from `skills/team-mode/references/profile-template.md` (name, initials, signed-in email, calendar and email providers, email folders, look-back, repeat control). In solo mode the profile holds only the daily-brief settings; leave the case table empty.

**Team (9A, first user):** set `firm_role: firm-manager` unless the user names someone else, and ask who the firm-wide backup will be (that person sets `firm-backup` in their own profile when they join). List every case folder; for each, ask manager, backup, subscriber, or not followed (default not followed). Ask the run cadence for `/manage-cases` (manual, daily, or weekly; manual is the dependable choice today). Set up the user's private inbox (Step 13). Create `_system/users/`, `_system/_queue/` (with `_applied/` and `_flagged/`), `_system/intake-seen/`, and `_system/manager-runs/`. Rebuild the roster: `team.py roster --write`.

### Step 9B: Switch a Solo Firm to Team Mode

Run by the firm's current user. Confirm, then: set `team.mode: team`; make the user firm-wide manager and manager of every active case (add each to their profile's case table, letting them mark any as backup or subscriber instead); create the folders in 9A; set up the user's private inbox (Step 13); append §21 (Team Mode) of `references/protocols-template.md` to `_system/protocols.md` if it is missing; rebuild the roster; and run `team.py problems`. Then tell the user what each colleague does: install BartleBot, connect the BartleBot folder, and run `/setup` (join).

### Step 10: Optional Scheduled Tasks

Offer these; the user picks which, the time, and the frequency. Write each prompt so it calls only tools that exist in a scheduled cloud run (connectors and the computer link), test-fire each once, and tell the user which approval setting it received and how to change it. Any task that needs the computer and starts without the BartleBot folder writes nothing and reports the failure (a manager run writes its `_FAILED.md` file, `/manage-cases` Step 0).

| Task | What it does | Needs the computer |
|---|---|---|
| Daily brief | The daily-brief skill, delivered as a chat message. Writes nothing. | Only to read case files; it falls back to a connector for reading |
| Time write-up | The timesheets skill for the day; saves the draft workbook for review; never posts it. | Yes |
| Manager run | `/manage-cases` (team mode, managers only) on the profile's `run_cadence`. | Yes |
| Dashboard refresh | Solo mode only: `/case-dashboard` refresh. | Yes |

Record the cadence in the profile (`run_cadence`).

### Step 11: Join an Existing Team

1. Create the user's profile (Step 9's profile fields; `firm_role: none`, or `firm-backup` if the firm-wide manager named this user).
2. Show the roster (`team.py roster`). For each case, offer manager (unmanaged cases only), backup (where none is named), subscriber, or not followed (the default).
3. Confirm the user's connectors (calendar, Todoist, email) and the firm deadlines calendar's sharing; ask the dashboard owner to grant access if a dashboard is in use.
4. If the user manages any case, ask the run cadence.
5. Set up the user's private inbox (Step 13).
6. Rebuild the roster and run `team.py problems`; report a double claim at once. Nothing else is created: the firm's `CLAUDE.md`, protocols, templates, and firm settings are shared and stay as they are.

### Step 12: Edit Your Own Settings

Change only the signed-in user's profile: cases and roles (same limits as Step 11), `away_until` ("I'm out until …"), `run_cadence`, email settings, the private inbox (Step 13). Then rebuild the roster and report any problem it shows. Never edit another person's profile; if a case needs a different manager, the current manager changes their own profile first.

### Step 13: Private Inbox (team mode)

Each user drops documents into their own inbox, a folder that only they can see, so no two people's Claude ever process the same file (team-mode skill, "Intake (team mode)").

1. **Create the folder.** Ask the user to create a folder named `BartleBot Inbox` (any name works) **outside the shared BartleBot folder**: in their own, unshared Dropbox or OneDrive space, or in Documents. It must not sit inside the BartleBot folder or any folder shared with colleagues. Ask for its full path.
2. **Connect it in Cowork** beside the BartleBot folder, so Claude can read it in this and later sessions. Confirm it appears among the session's connected folders; create `_processed/` inside it.
3. **Record it:** `inbox_folder: "<full path>"` in the user's own profile.
4. **One-click dropping.** Walk the user through these Windows steps (Claude cannot create them):
   - **Send to:** press Windows+R, type `shell:sendto`, press Enter. In the folder that opens, right-click > **New > Shortcut**, browse to the BartleBot Inbox folder, and name the shortcut `BartleBot Inbox`. From then on, right-click any file > **Send to > BartleBot Inbox** copies it there.
   - **Quick Access:** in File Explorer, right-click the BartleBot Inbox folder > **Pin to Quick access**.
   - On a Mac: drag the folder into the Finder sidebar's Favorites.
5. **Scheduled tasks** that process the inbox need the private inbox attached as well as the BartleBot folder.

Tell the user: drop documents in the BartleBot Inbox (or attach them in chat), then run `/process-inbox`. The shared `_inbox/` is not used in team mode.

### Important Notes

- Check for existing files before writing. If `_system/protocols.md` already exists, it likely has been customized — do NOT overwrite it, `CLAUDE.md`, or `firm-settings.md` without explicit confirmation. Join and edit modes never write them.
- The protocols template uses `{your-calendar-id}` and `{your-todoist-project-id}` placeholders. These must be filled in by the user.
