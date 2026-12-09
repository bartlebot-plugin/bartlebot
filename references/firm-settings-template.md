---
# Firm settings — one file per firm, kept at <BartleBot folder>/_system/firm-settings.md.
# Written by /bartlebot:setup from the user's answers; edit by hand or ask Claude ("update the firm settings").
# Unknown values stay {verify}. Never guess a bar number, address, or phone number.
firm:
  name: "{verify}"                      # e.g. Smith & Jones LLP
  short_name: "{verify}"                # used in the fee agreement, e.g. S&J
  street: "{verify}"                    # e.g. 100 Main Street, Suite 200
  city_state_zip: "{verify}"            # e.g. Austin, Texas 78701
  address: "{verify}"                   # one line: street, city, state ZIP
  phone: "{verify}"                     # as it should print, e.g. (512) 555-0100
  fax: "{verify}"                       # or "" if none
  conference_line: ""                   # default dial-in for meeting and call invites (optional), e.g. "555-010-0100, no PIN"
  website: "{verify}"                   # e.g. www.smithjones.com
  email: "{verify}"                     # general firm address, e.g. info@smithjones.com
  email_domain: "{verify}"
  office_county_city: "{verify}"        # fee agreement payment clause, e.g. Travis County, Austin, Texas
  state: "{verify}"                     # governing law in the contingent fee agreements, e.g. Texas
  county: "{verify}"                    # where obligations are performable, e.g. Travis County
fees:
  contingency: "{verify}"               # contingent fee agreements, written out, e.g. forty percent (40%)
  contingency_after_appeal: "{verify}"  # after a notice of appeal, e.g. forty-five percent (45%)
team:
  mode: solo                            # solo | team (team-mode skill); setup Step 9 sets it
  storage: dropbox                      # dropbox | sharepoint (library synced to each computer)
vault:
  name: BartleBot                       # the BartleBot folder's name (and Obsidian vault name); setup asks, default BartleBot
practice:
  areas: "{verify}"                     # e.g. consumer class actions; employment; commercial litigation
  posture: "{verify}"                   # plaintiff | defense | both
  class_actions: false                  # true if the firm handles class, collective, or representative actions
  screening_criteria: ""                # optional: path to the firm's own new-matter screening criteria, e.g. _system/case-screening-criteria.md; the case-evaluation skill reads it first
  jurisdictions: "{verify}"             # states and federal districts where the firm usually litigates, e.g. Texas; S.D. Tex.; N.D. Cal.
  citation_manual: bluebook             # bluebook | california-style-manual | another state's manual; a court's own rule governs
calendars:
  provider: google                      # google | outlook (setup asks; protocols §11 "Calendar Tools by Provider")
  time_zone: "{verify}"                 # IANA name, e.g. America/Chicago; Outlook event times use it
  access: connector                     # connector | web. web: no calendar connector; Claude works in the calendar's web page through Claude in Chrome (protocols §11, "Calendar and email on the web"); a user's profile can override it
  deadlines_calendar: "{verify}"        # calendar ID for court deadlines (Google calendar ID, or the Outlook calendar's id)
  deadlines_calendar_name: "{verify}"   # its display name (Outlook searches calendars by name)
  firm_calendar: "{verify}"             # calendar ID for firm events (optional)
dms:
  name: ""                              # the firm's document management system, if any (e.g. NetDocuments, iManage, SharePoint); empty: none
  search_url: ""                        # browser address that lists one matter's documents, newest first, with {matter} for the matter number; empty: the morning run skips its document pass
tasks:
  app: todoist                          # todoist | tasklist | none (setup asks)
  page_url: ""                          # tasklist: the Case Dashboard URL (setup writes it)
  firm_project: "{verify}"              # todoist only: project for firm-level tasks that belong to no case
  firm_project_id: "{verify}"           # todoist only
billing:
  system: none                          # freshbooks | none (none: timesheets drafts entries only)
  lookup_file: _system/cm-lookup-data.json   # projects, services, people (FreshBooks firms)
  lookup_sheet: "{verify}"              # the spreadsheet the lookup file is synced from
  sync: "{verify}"                      # the tool that syncs it, e.g. n8n
  submit_path: "{verify}"               # how reviewers post an approved timesheet
  file_request_url: ""
  timesheet_assistants: _system/timesheet-assistants.md
  general_project: "{verify}"           # catch-all project when no billable matter fits
  general_project_id: "{verify}"
  general_client_id: "{verify}"
  confirmation_sender: "{verify}"       # address that sends "Timesheet posted:" emails
templates:
  folder: _system/templates             # the firm's own Word templates; skills use these before the plugin's
  counsel_block: []                     # initials of the attorneys listed in court-filing counsel blocks, in order
  default_signer: "{verify}"            # initials of the attorney who signs filings, notices, and letters by default
  fee_agreement_signer: "{verify}"      # initials of the attorney who signs fee agreements (often the managing partner)
  typist_initials: ""                   # optional; letters end "{Attorney Initials}/{Typist Initials}"
word:
  court_line_spacing: exact             # exact | double | template. Court papers without line numbers. exact: text at exactly 24 pt (default).
                                        # double: Word's "Double." template: keep the spacing of the firm's own templates (conventions §43).
plugin:
  updates: github                       # github | developer. github: BartleBot is installed from GitHub and updates itself (most firms).
                                        # developer: the firm maintains its own copy of the plugin and builds it. The learn skill reads this.
---

# People

One row per person. `role`: attorney | paralegal | staff. `letterhead` names the .dotx in `_system/templates/`
(setup creates `<Initials> Letterhead.dotx` for each attorney). Bar admissions: list each as `ST 12345678`
(two-letter state code, then the number), separated by semicolons; leave `{verify}` rather than guessing.
`Title` and `Hourly rate` (e.g. `Partner`, `$500`) build the rate schedule in the hourly fee agreement; leave `—` for anyone who does not bill by the hour.

| Name | Initials | Role | Email | Bar admissions | Letterhead | Signature image | Timekeeper | Title | Hourly rate |
|---|---|---|---|---|---|---|---|---|---|
| {verify} | {verify} | attorney | {verify} | {verify} | {Initials} Letterhead.dotx | — | yes | {verify} | {verify} |

# Notes

- Who drafts time for whom: `_system/timesheet-assistants.md`.
- `word.court_line_spacing` is the firm's choice of line spacing for court papers; the Word skills pass it to the converter. Line-numbered pleading paper stays at exactly 24 pt.
- `practice` tells skills which forums and citation manual to expect; it never overrides a case's court. The firm's forum-specific rules (deadlines, conferral requirements, filing formats) go in `_system/protocols.md`.
- Co-counsel and opposing counsel are case facts: they belong in each case's `08-contacts.md` and `00-master-summary.md`, not here.
