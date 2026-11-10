---
name: open-case
description: Set up a new case after engagement. Creates the case's task list (Todoist project) and initial tasks, calendars limitations deadlines, drafts the client preservation letter, sets up news monitoring, and ensures all case analysis files are populated. Use when the firm has been retained on a new matter and needs to convert it from evaluation to active case.
argument-hint: '<case short name and any special instructions>'
---

# Open Case

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

You have been asked to set up a new case after the firm has been formally retained. This command walks through every step required to convert a potential matter into an active case file, create external tracking (tasks, calendar), and send the required client communications.

**Case:** named in the user's request (when the skill is typed as a command, it appears after this file as ARGUMENTS).

---

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before writing anything. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Opening a case makes the user its manager: add the case to the user's own profile as manager, ask who will back it up (that person adds it to their own profile), and rebuild the roster (`team.py roster --write`). The case-index row (Step 5) goes to the firm queue `_system/_queue/` unless the user is the firm-wide manager. Solo mode: no change.

## Step 1: Identify the Case and Load Context

1. Read `_system/case-index.md` to find the case.
2. If the case folder already exists (from a prior evaluation), read `00-master-summary.md` to load context.
3. If no folder exists yet, ask the user for the case caption, parties, court, and any founding documents (complaint, fee agreement, etc.).
4. Read the fee agreement or engagement letter if available — extract: client name, defendants, class definition, fee structure, execution date.

## Step 2: Ensure Folder Structure Is Complete

Verify the case folder has the full directory structure per `_system/protocols.md` Section 1, and create any missing folders or files — the standard case tree (00–08 analysis files; `docket/`, `discovery/requests/`, `discovery/responses/`, `depositions/`, `correspondence/`, `key-documents/`, `legal-research/`, `court-procedures/`, `jury-charge/`, `work-product/` (with `work-product/meeting-notes/`), `press/` (created when first needed), `drafts/`, `templates/`, `settlement/`, `engagement/`).

If any template files (00–08, and `09-update-log.md`) are missing, copy them from `_system/templates/`. Scaffold `08-contacts.md` with the 00–07 files (protocols Section 1; template `08-contacts.md`): Client; Our Counsel (firm address and phone; a table of name, role, email, direct line, source; co-counsel); Opposing Counsel; Defendant Registered Agent; Court; Other (regulators, experts, vendors). Every entry carries a Source column; unknown fields are `{placeholders}`. Fill it from the engagement documents and the complaint as far as they go, and update it whenever new counsel, court staff, or contact details appear.

The `templates/` folder holds the case's Word shell documents (pre-formatted caption, signature block, and styles) per the **bartlebot:word-templates** skill. Create the empty folder now; create the first shell when the first court filing is drafted in the case. When that first shell is created, set its core `Subject` property to the lead case number so every copy inherits it; leave `Title` as the placeholder fragment (word-templates skill; word-document-conventions §14).

## Step 3: File the Engagement Documents

0. If `_intake/` holds a folder for the client or any named plaintiff, move it into the case's `engagement/` (keep the folder name). The intake record's device list feeds the preservation letter in Step 8.

1. Move the fee agreement (and any other engagement documents) from `_inbox` to `engagement/` with the naming convention `YYYY-MM-DD_description.pdf`.
   - If no executed fee agreement is in `_inbox` or already in `engagement/`, stop here: prepare one with the fee-agreement skill (`skills/fee-agreement/SKILL.md`) and wait for the executed copy before continuing. The rest of this command assumes an executed agreement exists.
2. Update `00-master-summary.md`:
   - Change **Phase** from "Case Evaluation" to "Pre-Filing — Engaged" (or the appropriate phase).
   - Add the **Engagement Date**.
   - Add a **Fee Agreement** file reference.
   - Add a **Fee Structure** section with key terms from the agreement.
3. Move processed documents from `_inbox` to `_processed`.

## Step 4: Register Case with the Billing System and the Lookup Sheet

Read the `billing:` block of `_system/firm-settings.md`. If `billing.system` is `none`, skip this step. For a FreshBooks firm, this step adds the new matter to FreshBooks and to the firm's lookup spreadsheet (`billing.lookup_sheet`), so the timesheets skill recognizes the new case on its next sync.

1. **Ask the user for the FreshBooks ProjectID and ClientID** for this new matter.
   - If the user has already created the project in FreshBooks, ask them for the IDs (they appear in the FreshBooks project URL: `https://my.freshbooks.com/#/project/PROJECT_ID`).
   - If the user has NOT yet created the project in FreshBooks, ask them to do so now and report the IDs back. Provide the URL https://my.freshbooks.com/#/projects and remind them to set the client, project name, and billing rate.
   - Also confirm the **FullName** to use (firm convention is `[Case Short Name]-[Matter Number]`, e.g. `Acme-Smith - A01.261`).
   - Confirm the **Status** — almost always `Active` for a newly-engaged matter.

2. **Present the row to the user** in the exact format the Sheet expects:

   | ShortName | FullName | ProjectID | ClientID | Status |
   |-----------|----------|-----------|----------|--------|
   | [from above] | [from above] | [from above] | [from above] | Active |

   Tell the user: "Add this row to the **Projects** tab of the firm's lookup spreadsheet ([`billing.lookup_sheet`]). Easiest way: open the spreadsheet, click the empty row below the last project on the Projects tab, and paste the five values across columns A-E."

3. **Inform the user about sync timing:**
   - The sync workflow (`billing.sync`) refreshes the lookup file (`billing.lookup_file`) on its schedule.
   - The new matter will appear in timesheet generation after that sync.
   - To pick it up sooner, the user can run the sync workflow manually.

4. **Do NOT attempt to call any webhook or write to the Sheet from inside Cowork** — the sandbox cannot reach sync services or Google APIs. Manual edits to the spreadsheet are the expected workflow.

## Step 5: Update Case Index

Update the case's row in `_system/case-index.md`:
- Change Phase to reflect active status.
- Update Next Key Deadline to the most pressing limitations deadline.
- Update the Last Updated date.

## Step 6: Set Up the Case's Tasks

Follow `tasks.app` in `_system/firm-settings.md` (protocols Section 12):

1. **The case's list.** Todoist: create a Todoist project named after the case short name (e.g., "Smith-v-Acme") and record its ID in the Section 12 Case Lists table. Task List: nothing to create; the case folder name is the list. `none`: skip this step's writes and list the tasks below in the Step 12 summary.
2. Create initial tasks (duplicate check first):

| # | Task | Priority | Due |
|---|------|----------|-----|
| 1 | Send client preservation/obligations letter | P2 | This week |
| 2 | Send document preservation letters to Defendants | P2 | Within 2 weeks |
| 3 | Set up Google News alerts | P3 | This week |
| 4 | Finalize venue selection | P2 | {based on case posture} |
| 5 | Draft complaint | P2 | {based on case posture} |

Priorities follow protocols Section 12: P2 is the default; P1 only where delay causes real prejudice. Adjust tasks based on the case's current posture. If the complaint has already been filed, replace pre-filing tasks with post-filing tasks (e.g., build out court procedures, research judge, calendar responsive deadlines).

**PAUSE.** Present the proposed tasks (and, for Todoist, the new project) to the user for confirmation before creating them.

## Step 7: Calendar Limitations Deadlines

1. Review `06-deadlines-and-tasks.md` for all statute of limitations deadlines applicable to the **retained client** (not potential future plaintiffs who have not yet retained the firm).
2. Create events on the **Deadlines calendar** as our deadlines, per `_system/protocols.md` Section 11: Google — all-day, with the statute-of-limitations reminder (30 days); Outlook — the deadline event plus the 30-day SOL warning event (§11, "Calendar Tools by Provider").
3. Only calendar deadlines for the retained client. Other potential plaintiffs' deadlines should be tracked in `06-deadlines-and-tasks.md` but not calendared until they are formally retained.

**PAUSE.** Present the Section 11 confirmation table and wait before creating anything.

## Step 8: Draft Client Preservation Letter

Draft a letter to the client covering these topics:

1. **Welcome and confirmation of engagement.**
2. **Document preservation obligations** — Reference the specific section of the fee agreement that addresses client duties (e.g., Section 3.1). Instruct the client to preserve all documents, emails, text messages, photos, screenshots, and other electronic information related to their claims. If in doubt, keep it. Offer to store originals.
3. **Email preservation** — Instruct the client to keep relevant emails in a separate folder and forward them as attachments (not inline forwards) to preserve metadata.
4. **Public statements** — Instruct the client not to make any public statements (including social media) about the case and not to contact any opposing party about matters related to their claims. Remind them that even private communications with friends and family could be discoverable. Attorney-client privilege protects only communications with counsel.
5. **Next steps** — Brief description of what happens next (venue selection, complaint drafting, etc.).

Use the template in `_system/templates/client-preservation-letter.md` if one exists. Otherwise, use the standard template below as a starting point and customize it for the specific case:

```
Dear [Client Name],

Thank you for retaining [Firm Name] to represent you in this matter. We look forward to working with you.

[As we prepare to file the Complaint, / Now that this lawsuit has begun,] I want to remind you of a few important obligations under our fee agreement[ and as a class representative — class matters only].

[Document preservation section — reference specific fee agreement section]

[Email preservation section]

[Public statements and communications section — name the specific opposing parties]

[Next steps]

Thanks, and I look forward to working with you on this matter.

Sincerely,
```

Save the letter to the case's `correspondence/` folder with the naming convention `YYYY-MM-DD_client-preservation-letter.md`.

## Step 9: Set Up News Monitoring

Include instructions for the user to set up Google News alerts for relevant search terms. Suggested alerts:

- The defendant company name(s) (e.g., "Acme Corporation")
- The project name (e.g., "Project Atlas" or "the Riverside data center")
- Key industry terms relevant to the case (e.g., "price-fixing agreement")

Provide the Google Alerts URL: https://www.google.com/alerts

Suggest the following settings:
- **How often**: As-it-happens or Once a day
- **Sources**: Automatic
- **Language**: English
- **Region**: United States
- **How many**: Only the best results
- **Deliver to**: The user's email

## Step 10: Update Deadlines

Update `06-deadlines-and-tasks.md` with any deadlines established in this process (statute of limitations dates for the retained client, engagement-driven dates), each with its source and the calendar event ID from Step 7. Do not copy the tasks into the file — the task app is the system of record for tasks (protocols Section 12).

Add a dated entry to the Update Log.

## Step 11: Assign Calendar Nickname

If the case does not already have a calendar nickname, assign one and add it to the nickname table in `_system/protocols.md` Section 11.

## Step 12: Final Summary

Present a summary to the user:

1. **Case status**: Confirmed as active — phase, engagement date, fee structure
2. **Files created/updated**: List all case files that were modified
3. **Billing system + lookup sheet** (if the firm uses one): Confirm the project was added to the lookup spreadsheet and is visible to the firm's timesheet users
4. **Tasks**: Number of tasks created and where (Todoist project name, or the Task List); with no task app, the proposed tasks
5. **Calendar entries**: List of deadlines calendared
6. **Client letter**: Filed location and status (draft for review / ready to send)
7. **News alerts**: Search terms to set up
8. **Manual follow-ups**: Any items that require manual action (e.g., connecting the Todoist connector, setting calendar reminder preferences, sending the letter)
