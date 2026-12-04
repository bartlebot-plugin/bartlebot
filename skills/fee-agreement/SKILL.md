---
name: fee-agreement
description: Prepare a client fee agreement for signature from the firm templates — the class-action power of attorney and contingent fee agreement (class matters), the individual contingent fee agreement, or the hourly fee agreement (defense and other hourly matters). The plugin's generic templates carry Texas (and, in the hourly agreement, California) provisions; a firm practicing elsewhere replaces them with its own in _system/templates/. MANDATORY TRIGGERS - fee agreement, contingent fee agreement, hourly fee agreement, hourly engagement, retainer agreement, engagement agreement, POA, power of attorney, class representative agreement, prepare a fee agreement, send for signature, engagement letter for a new client. Use whenever the firm is engaging a client or class representative and needs the signature-ready agreement.
---

# Client Fee Agreements

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

Each agreement is prepared from a fixed template; the drafting work is filling a handful of fields correctly and verifying nothing else moved.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before filing the agreement into a case folder or updating its case files. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. The agreement draft is a new file and is written as usual. Solo mode: no change.

## Which Agreement

The matter decides the template. Read the case's `00-master-summary.md` (Posture and Class Action Status), the evaluation memo, or the intake record (its Posture and Class track rows); if the case folder does not exist yet, ask.

| Matter | Template | Notes |
|---|---|---|
| Class matter — pleaded or proposed as a class action, and the client is, or may become, a class representative | `POA and Contingent Fee Agreement.dotx` | Power of attorney and contingent fee; class provisions (class counsel duties, service awards, court-approved fees and settlement) |
| Any other contingent-fee matter — the client is bringing claims individually | `Individual Contingent Fee Agreement.dotx` | The class agreement without its class provisions; adds a settlement-consent clause |
| Hourly matter — defense, business disputes, advice, or a plaintiff-side matter billed by the hour | `Hourly Fee Agreement.dotx` | Deposit, rate schedule, expenses, lien, state bar notices |

- A defense-side client gets the hourly agreement. The contingent agreements assume the client is asserting claims.
- A collective action (for example, under 29 U.S.C. § 216(b)) or a state representative action is not a Rule 23 class action, and the class agreement's terms (class counsel duties, class settlement approval) may not fit it. Ask the attorney which template to use.
- A fee arrangement none of the three covers (flat fee, hybrid, insurer-paid defense under billing guidelines) has no template here. Stop and ask.

If the matter type is unclear, ask. Never adapt one agreement into another by editing a copy.

## Source Templates

Use the firm's copy in `_system/templates/` (a fill guide may sit beside the class agreement as `POA-and-Fee-Agreement-README.md`). A firm template there takes precedence over the plugin's (template lookup, word-document-conventions §15). **A fill guide controls.** When a firm template has a fill guide beside it (`<template name>-README.md`, or `POA-and-Fee-Agreement-README.md` for the class agreement), read it first and fill the placeholders it lists, the way it says; the What to Fill tables below then apply only where the guide is silent. A firm's own agreement can be a different document from the plugin's: for example, an engagement letter shared by several co-counsel firms, with a co-counsel list, a division of fees, and a different signer (`templates.fee_agreement_signer`). Its guide, not this skill's tables, says what each placeholder takes; a value the guide asks for that the file does not supply is a question for the attorney, never a guess. Only when the firm has none, use the plugin's generic version in `skills/fee-agreement/references/templates/` and fill its firm placeholders (`{Firm Name}`, `{Firm Short Name}`, `{Firm County and City}`, `{Firm State}`, `{Firm County}`, `{Contingency Percentage}`, `{Appeal Percentage}`, `{Signing Attorney}`, and the hourly rate schedule) from `_system/firm-settings.md` — or better, run `/bartlebot:setup` Step 5A, which writes filled copies. Copy the template; never edit it in place.

**The plugin's templates are written for Texas, with one California notice.** They were drafted for a firm practicing in Texas and California and carry these provisions:

| Template | State-specific provisions |
|---|---|
| `POA and Contingent Fee Agreement.dotx` | "STATE OF / COUNTY OF" heading; State Bar of Texas grievance notice |
| `Individual Contingent Fee Agreement.dotx` | "STATE OF / COUNTY OF" heading; State Bar of Texas grievance notice |
| `Hourly Fee Agreement.dotx` | State Bar of California notice; State Bar of Texas notice; Texas Lawyers' Creed notice |

Filling `{Firm State}` changes the governing-law clause only; it does not change these notices. A firm practicing in another state must replace the plugin's templates with its own, carrying that state's required notices and terms (fee-agreement writing and signature requirements, contingent-fee disclosures, bar notices, arbitration-of-fee-dispute notices, and the like), and save them in `_system/templates/` under the same file names before use. This skill does not know other states' requirements and does not add or remove notices itself.

## Jurisdiction Check

Run before every draft.

1. Identify the template's state: read the text of the template you are about to use and list the states named in its bar notices, creed, and heading. For the plugin's generic templates, that is the table above.
2. Identify the case's state: the court's state from `00-master-summary.md` (or the evaluation memo or intake record before filing) and the client's state of residence.
3. If the case's state or the client's state is not one the template addresses, warn the attorney before drafting, in these terms: "This agreement's template carries [Texas / California] provisions. This matter is in [state] [and the client lives in state]. Confirm the template meets [state]'s requirements, or put the firm's [state] template in `_system/templates/`." Proceed only on the attorney's instruction, and repeat the warning in the delivery report.

Do not edit, delete, or add state notices to satisfy the check. The attorney decides; the firm's own template is the fix.

## Before Drafting

1. Confirm the client's full legal name as it will appear on the signature line, and the state and county of the client's residence. Do not derive the county from a property address in the file - the client may have moved. Ask.
2. Confirm the defendant or defendants to be named in section 1.1. Match the operative or draft complaint; where the complaint names one defendant, name that one and let the template's "and any related or involved entities" carry the rest.
3. Check the case's `engagement/` folder for an existing executed agreement. If one is there, stop and ask before preparing another.
4. Class agreement only: read the case evaluation memo or `00-master-summary.md` for the proposed class definition, and confirm the matter is pleaded or proposed as a class action.
5. Hourly agreement only: confirm the matter description, the initial deposit and its due date, the maximum later deposit, and the state whose law governs. Ask; never assume an amount.

## What to Fill — Class Agreement

| Location | Placeholder | Fill with |
|---|---|---|
| Heading | `{State}` | Client's state of residence, all caps |
| Heading | `{County}` | Client's county of residence, all caps |
| Opening paragraph | content control "Client" | Client's full legal name |
| 1.1 | `{complaint}` | Plain-language description of the conduct causing damages, phrased to follow "as a result of, among other things," and to end before "You wish to bring a lawsuit(s)" |
| 1.1 | content control "Defendant" | Named defendant(s) |
| 2.1 | `{class definition}` | Short general class description, phrased to follow "all persons who" and ending with a comma before "although this class definition may be adjusted" |
| 5.6 | `{his/her}` | Client's pronoun |
| Signature block | `{year}` | Year of signature; leave day and month blank for DocuSign |
| Signature block | content control "Client" | Client's full legal name |

Write the 1.1 description in the plain language of the harm, not in the vocabulary of the claims. The client reads this paragraph to decide whether it describes what happened to them.

## What to Fill — Individual Contingent Agreement

The same fields as the class agreement except `{class definition}` (there is none), with the same content controls. `{his/her}` is in 5.5 (Consent to Sharing of Attorneys' Fees).

## What to Fill — Hourly Agreement

| Location | Placeholder | Fill with |
|---|---|---|
| Opening paragraph | `{Full Client Name}` | Client's full legal name (an entity's full name) |
| Throughout | content control "Client" (bound to `docProps/app.xml` -> `Company`) | The short name used in the body — "Client" unless the attorney wants the client's name |
| 1.1 | `{describe matter}` | The matter, in a phrase that follows "in the following matter:" |
| 3.1 | `{amount}`, `{date}` | Initial deposit and its due date |
| 3.1 (second paragraph) | `{amount}` | Maximum later deposit before a trial or arbitration date is set |
| 5.3, 5.4 | `{State}` | Governing-law and venue state |
| Signature block | "By:" / "Its:" | For an entity client, the signer's name and title; delete both lines for an individual |

The rate schedule (3.2) comes from the firm's template. If a filled rate is out of date, stop and ask; do not change rates in a client's copy without the attorney's approval. The 4.6 lien paragraph needs both parties' initials.

## Content Controls - The Failure Mode

Several fields are Word content controls bound to document properties, not plain text:

- Contingent agreements: "Client" (opening paragraph and signature line) is bound to `docProps/core.xml` -> `dc:subject`; "Defendant" (section 1.1) is bound to `docProps/app.xml` -> `Company`.
- Hourly agreement: every "Client" control is bound to `docProps/app.xml` -> `Company`.

Replacing the visible run text alone is not enough. Word refreshes a bound control from its property when the document opens, so a document that looks right in the XML reverts to "Client" and "Defendant" on the client's screen. Set the property and the cached run text together. Placeholder runs carry yellow highlighting (`<w:highlight w:val="yellow"/>` or a `FFFF00` shading); strip it from every run you fill.

## Converting the Template to a Document

The template is a `.dotx`. Saving it as `.docx` requires changing the `[Content_Types].xml` override for `/word/document.xml` from `wordprocessingml.template.main+xml` to `wordprocessingml.document.main+xml`. Everything else in the package carries over unchanged - rezip the full original entry list and verify no part is missing.

## Terms That Do Not Change Without Partner Approval

- The contingency percentages (the firm's standard, `fees:` in `_system/firm-settings.md`). The closing sentence stating that the percentage is negotiable must remain.
- The expense schedule (copy rates, CD/DVD charges, fax, mileage, overtime) and, in the hourly agreement, the rate schedule.
- The governing-law and performance clause (`firm.state` and `firm.county` in the firm settings).

If a client asks to negotiate any of these, stop and bring it to the partner. Do not edit the term and report it afterward.

## Delivery and Filing

- Save as `<YYYY-MM-DD>_<lastname>-fee-agreement.docx` in the case's `engagement/` folder.
- Report every filled field back to the attorney with its source, and flag anything taken from an inference rather than a document. Repeat any jurisdiction-check warning.
- The executed copy (DocuSign PDF or scan) replaces nothing - file it alongside, same naming pattern with the execution date.
- After execution, update `00-master-summary.md` (Engagement Status) and the `_system/case-index.md` phase column.

## Verification Before Sending

1. Extract the document text and confirm no `{` placeholder remains.
2. Confirm the client's name appears in both the opening paragraph and above the signature line.
3. Class agreement: confirm the 2.1 sentence reads grammatically from "all persons who" through "although this class definition may be adjusted."
4. Confirm no yellow highlighting survives.
5. Confirm the page count and section headings match the template - a rezip that drops a part is silent.
