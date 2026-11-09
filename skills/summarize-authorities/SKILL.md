---
name: summarize-authorities
description: Summarize key case authorities for brief writing, hearing preparation, or oral argument. Pulls cases from PDFs in the inbox, requests Westlaw copies using standard citation format, generates structured case summaries, and files them according to system protocol. Use when preparing for hearings, analyzing authorities, or building reference materials.
argument-hint: '<optional: specific cases to summarize, or a brief/document to extract authorities from>'
---

# Summarize Authorities Command

Create structured case summaries for reference during brief writing and argument preparation.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before updating `04-legal-issues.md` or other case files. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Opinions and summaries filed into `legal-research/` are new files and are written as usual; an opinion that would replace an existing file is queued. Solo mode: no change.

## Step 1: Identify Cases to Summarize

Determine which cases need summaries:

- If the user specified particular cases, use those.
- If the user pointed to a brief or document, read it and extract all substantively cited authorities (skip passing references and Table of Authorities-only citations).
- If there are PDFs in the `_inbox` folder that contain case authorities, extract cases from those.
- If working on an active drafting task, identify the key authorities cited by both sides.

## Step 2: Check for Existing Copies and Summaries

1. Search the case working directory for existing copies of each identified case.
2. Search for existing case summary files (format: `[CaseName]_Case_Summary.md`).
3. For cases that already have summaries, skip to Step 4 unless the user requests updated summaries.

## Step 3: Request Missing Cases

For cases where you do not have copies, present the user with a retrieval list.

**Format each citation as: volume number, reporter abbreviation, starting page number only.**

Examples:
- `123 F.Supp.2d 345`
- `456 F.3d 789`
- `78 Cal.App.4th 901`

**When requesting multiple cases, present a single semicolon-separated string:**

```
123 F.Supp.2d 345; 456 F.3d 789; 78 Cal.App.4th 901
```

**Do not include** party names, years, court identifiers, parentheticals, pinpoint cites, or any other information in this retrieval string. Volume, reporter, starting page only. The user will copy and paste this string directly into Westlaw.

Wait for the user to provide the case documents before proceeding.

## Step 4: Create Summaries

For each case, load and follow the **opinion-summary** skill to produce a structured summary.

If the cases are being summarized in connection with specific briefs, include the "Cited by" section showing how each party uses the case. If summarizing for general reference or hearing prep, the "Cited by" section can be adapted to note the context in which the case is relevant.

## Step 5: File Summaries and Case PDFs

Save each summary according to the system protocol:
- **Summary files**: Use format `[CaseName]_Case_Summary.md`. File in the case folder's `legal-research/case-summaries/` subfolder.
- **Case PDFs**: File in the `legal-research/` subfolder(s) for each legal issue the opinion addresses. Use the short case name as the filename (e.g., `Smith v Facebook Inc.pdf`). If two opinions share the same case name, add a court parenthetical (e.g., `Smith v Facebook Inc (ND Cal).pdf` and `Smith v Facebook Inc (9th Cir).pdf`). Do not use Westlaw download numbers or other numeric prefixes. A single opinion may be filed in multiple issue subfolders if it is relevant to multiple issues.
- If cases relate to multiple matters, file in each relevant case folder.
- Each summary links its opinion PDF (the Westlaw copy) with a relative link on a **File:** line under the title (opinion-summary skill, "Link to the Opinion"; protocols §20). If any summary lacks it, run `_system/scripts/link_summary_pdfs.py` on the case; then run the link check on each case touched.

Present the user with a list of completed summaries and note any cases that still need copies or further analysis.
