# Time Entry Format Reference

This file defines the exact formatting conventions for attorney time entries. These conventions ensure entries will withstand court scrutiny and demonstrate adequate work to justify fees.

## Description (Note) Formatting

### Verb-First Format
Every description clause begins with a present tense verb. Never start with "I" or the attorney's name.

**Approved opening verbs:**
- **Conference** — in-person meeting
- **Teleconference** — phone call or video call
- **Correspond** — email or letter communication
- **Prepare** — creating a document from scratch
- **Draft** — writing or composing
- **Review** — reading and analyzing
- **Revise** — editing existing work
- **Attend** — hearings, depositions, mediations
- **Research** — legal research
- **Analyze** — detailed analysis of facts or law

### Subject References
- Use "re:" to introduce topics. Never use "about," "regarding," "concerning," or "related to"
- Example: "Correspond with Jane Roe re: discovery responses."

### Multiple Activities in One Entry
- Separate different work activities with semicolons
- First clause starts with a capital letter
- After each semicolon, continue with a lowercase verb
- End the entire entry with a single period

**Example:**
"Review discovery documents re: motion to compel; conference with Jane Roe re: strategy; draft outline of opposition brief."

### Names
- Always use full names from the People lookup table
- Never use nicknames, first names only, or initials in the description
- Initials → full name from the People table in `_system/firm-settings.md` (e.g., "JQR" → "Jane Q. Roe")
- Nicknames → full name from the firm's matching rules (e.g., "Bob" → "Robert Smith")
- If a person is not in the lookup table, use their full name as written

### What NOT to Include in Descriptions
- Do NOT include the project/case name (it's already in the Project column)
- Do NOT include the date (it's already in the Date column)
- Do NOT include the attorney's own name (they're the timekeeper)
- Do NOT start with "I" or use first person

### Examples

**Good descriptions:**
- "Correspond with Jane Roe re: discovery responses; review revised document production log."
- "Teleconference with Jane Roe and John Smith re: mediation strategy."
- "Review opposition brief re: motion to dismiss; research case law on Article III standing."
- "Draft motion for leave to amend complaint; correspond with opposing counsel re: stipulation."
- "Attend deposition of corporate representative; conference with Jane Roe re: follow-up discovery."
- "Review and analyze expert report; correspond with expert re: supplemental analysis."

**Bad descriptions (and why):**
- ~~"Called Jane about discovery"~~ → Wrong verb form, uses "about," first name only
- ~~"I reviewed the brief for the Acme case"~~ → First person, includes case name
- ~~"Email to JQR re: stuff"~~ → Uses initials, vague subject
- ~~"Worked on motion"~~ → "Worked" is not an approved verb, too vague

## Duration Rules

### Billing Increments
All time is billed in 0.1 hour (6-minute) increments. Always round UP to the nearest 0.1.

### Conversion Examples
| Actual Time | Rounded Hours | Duration in Seconds |
|-------------|---------------|---------------------|
| 5 minutes | 0.1 | 360 |
| 6 minutes | 0.1 | 360 |
| 7 minutes | 0.2 | 720 |
| 15 minutes | 0.3 | 1080 |
| 20 minutes | 0.4 | 1440 |
| 25 minutes | 0.5 | 1800 |
| 30 minutes | 0.5 | 1800 |
| 45 minutes | 0.8 | 2880 |
| 1 hour | 1.0 | 3600 |
| 1h 15m | 1.3 | 4680 |
| 1h 30m | 1.5 | 5400 |
| 2h 3m | 2.1 | 7560 |

### Duration Estimates for Email-Based Entries
When inferring duration from email activity (no explicit time stated):

| Activity | Estimated Duration |
|----------|-------------------|
| Short email (1-2 sentences, routine) | 0.1 hours |
| Substantive email (paragraph+, requires thought) | 0.2 hours |
| Email with attachments requiring review | 0.3–0.5 hours |
| Multiple emails in one thread, same topic, same day | 0.2–0.4 hours (grouped) |
| Calendar meeting/call | Use actual calendar duration, round up to 0.1 |
| Document drafting (inferred from context) | 0.5–2.0 hours |
| Legal research session | 0.5–2.0 hours |

These are starting estimates. The human reviewer should always adjust based on actual knowledge of the work performed. Mark entries with estimated durations as "Medium" confidence at best.

### Shorthand Time References
If the source data contains informal time references:
- "morning" → 4.0 hours
- "afternoon" → 4.0 hours
- "all day" → 8.0 hours
- "quick" or "brief" → 0.1–0.2 hours
- No duration mentioned at all → 0.1 hours (minimum billable)

## FreshBooks JSON Schema

Each time entry submitted to FreshBooks via the API must conform to this structure:

```json
{
  "time_entry": {
    "is_logged": true,
    "duration": 7200,
    "note": "Review case law re: motion to compel; conference with Jane Roe re: strategy.",
    "started_at": "2026-04-07T09:00:00.000Z",
    "client_id": 1036795,
    "identity_id": 6570331,
    "project_id": 11057297,
    "service_id": 22046611
  }
}
```

### Field Notes
- **duration**: Always in seconds. Multiply decimal hours by 3600.
- **started_at**: ISO 8601 format. Use 09:00:00 as default time if only date is known.
- **client_id**: From the Projects lookup table (each project has a corresponding client_id).
- **identity_id**: The FreshBooks Person ID of the attorney/timekeeper. This is who performed the work.
- **project_id**: From the Projects lookup table.
- **service_id**: From the Services lookup table. This is the UTBMS-style task code.
- **is_logged**: Always true for completed time entries.
- **note**: The formatted description text.

## Spreadsheet to FreshBooks Mapping

The "FreshBooks Upload" sheet in the output spreadsheet maps directly to the API fields:

| Spreadsheet Column | FreshBooks API Field | Source |
|---------------------|---------------------|--------|
| started_at | time_entry.started_at | Date column + "T09:00:00.000Z" |
| duration | time_entry.duration | Hours × 3600 |
| project_id | time_entry.project_id | Project lookup by name |
| client_id | time_entry.client_id | Project lookup by name (same row) |
| service_id | time_entry.service_id | Service lookup by name |
| identity_id | time_entry.identity_id | People lookup by attorney name |
| note | time_entry.note | Description text |
| is_logged | time_entry.is_logged | Always TRUE |
