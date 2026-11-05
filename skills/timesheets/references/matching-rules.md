# Timesheet Matching Rules (generic)

This is the plugin's generic version. A firm keeps its own copy at `Claude Cases/_system/timesheet-matching-rules.md`, which the skill reads instead of this file when it exists; matter-specific cues, case-group call conventions, and co-counsel names belong there, never in the plugin. The structured tables (projects, services, people, with billing-system IDs) come from the firm's lookup data (`Claude Cases/_system/cm-lookup-data.json` or the firm's equivalent), which the skill reads at runtime.

---

## Project Matching Rules

- Match by ShortName first (fuzzy match OK — "Acme" matches "Acme-Smith - A01.261").
- Also match by matter number pattern (e.g., "A01" matches the Acme matter).
- Also match by full client name or partial name in email subjects/bodies.
- If an email references a case caption (e.g., "Smith v. Acme Corp."), match to that case's project.
- When one client has several projects, use the sub-name in the project's FullName to distinguish them.
- If uncertain, mark as "Low" confidence and note the ambiguity.
- Never leave a project blank or label it "UNMATCHED." If no specific billable matter fits, assign the entry to the firm's general/administrative project (named in the firm's copy of these rules) and mark it "Low" confidence so the reviewer can reassign it.
- Do not assign time entries to projects whose Status is "Completed" unless the user explicitly requests it.

## Subject-Matter Matching Cues

Some matters' subjects are not obvious from the case caption or ShortName alone. List them in the firm's copy, one bullet per matter: the project's FullName, then the words or names in email traffic that should match it. Example:

- **Acme-Smith - A01.261** — match any of: "merger agreement," "Project Atlas," or references to the target company's subsidiaries.

## Service Code Inference Rules

When the service is not explicitly stated, infer from the substantive work, not the medium. Always choose the **most specific** applicable code. **Prefer a motion practice, discovery, hearing preparation, appeal, or settlement code whenever the work relates to one** — an email or call about a pending motion is "11 - Motion practice," about a deposition is "07 - Depositions and preparation," about a hearing is "12 - Hearings and preparation," about an appeal is "17 - Appeal," and about a settlement is the applicable 13–16 code. Research tied to a specific motion is "11 - Motion practice," not "10 - Legal research." Treat **02 - Internal file and administrative work**, **09 - Communications with counsel and clients**, and **10 - Legal research** as last-resort codes — use them only when the work fits no substantive phase code.

**08 - Working with experts is not a catch-all either.** If expert-related work (declarations, expert coordination, expert correspondence) is being done in support of a settlement approval process or a specific motion, code it to **15 - Settlement approval process** or **11 - Motion practice** instead of 08. Reserve 08 for expert work that is not yet tied to a specific settlement-approval or motion task (e.g., initial expert retention, fee negotiation, or general expert-selection correspondence). More generally: whenever work is related to settlement approval or preparing a motion, code it to those specific service codes rather than a catch-all code (02, 08, 09, or 10).

When this preference would otherwise produce two entries for the same case and the same day — one for the expert-related piece, one for the settlement-approval or motion piece — combine them under the single more-specific code rather than splitting. Do not split a case's same-day entries unless there are two or more genuinely distinct, significant tasks that cannot fairly share one service code.

- Emails about interrogatories, requests for production, subpoenas → **04 - Written discovery**
- Emails about reviewing documents, production review → **05 - Document review**
- Emails about motions to compel, discovery disputes → **06 - Discovery motions**
- Emails about deposition scheduling, depo prep, transcripts → **07 - Depositions and preparation**
- Emails about expert reports, expert witnesses, Daubert → **08 - Working with experts** (unless tied to a specific settlement approval process or motion — use **15** or **11** instead)
- General correspondence with co-counsel, opposing counsel, clients → **09 - Communications with counsel and clients**
- Emails about legal research, case law, statutes → **10 - Legal research**
- Emails about motions (not discovery-related), briefs, replies → **11 - Motion practice**
- Emails about hearings, oral argument, court appearances → **12 - Hearings and preparation**
- Emails about mediation, mediation briefs, settlement conferences → **13 - Mediation and preparation**
- Emails about settlement terms, releases, settlement agreements → **14 - Settlement documentation**
- Emails about class notice, fairness hearings, settlement approval → **15 - Settlement approval process**
- Emails about claims administration, distribution → **16 - Settlement administration**
- Emails about appeals, appellate briefs → **17 - Appeal**
- Internal firm administrative emails (not case-specific) → **02 - Internal file and administrative work**
- Default for general correspondence that doesn't fit above → **09 - Communications with counsel and clients**
- Only use **00 - General** if truly uncategorizable.

**Case-group calls:** when one recurring call covers several related cases (a case group in `_system/case-index.md`), the firm's copy may say how to split it — e.g., 0.1 hour to each case in the group under "09 - Communications with counsel and clients" — rather than attributing the full call to one case or to the firm.

## Co-Counsel Name Expansion

Outside attorneys referenced in time entries, listed in the firm's copy. No billing-system IDs needed — used to expand short references to full names in entry descriptions.

Write the full name in the entry; the short name is how the person appears in email and calendar traffic.

| ShortName | FullName |
|-----------|----------|
| Jane | Jane Roe |

Add a row when a new co-counsel appears; if a short name could mean two people, ask rather than guess.
