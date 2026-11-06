---
name: deposition-outline
description: Create comprehensive deposition outlines for adverse and third-party witness depositions in civil litigation. Use when preparing questions for upcoming depositions, organizing examination topics, or creating witness interview guides. Triggers include requests to prepare deposition questions, draft examination outlines, or organize topics for witness testimony.
---

# Deposition Outline Skill

## Output Format

Draft the outline in Markdown, then convert it to Word with the convert-to-word skill and `Depo Outline.dotx` — the firm's own copy in `_system/templates/` when one exists, otherwise the plugin's (Arial and Times New Roman):

`python {md2docx} outline.md "YYYY-MM-DD_Depo_Outline_[Deponent].docx" --reference "<BartleBot folder>/_system/templates/Depo Outline.dotx" --title "[Case] Depo – [Deponent]" --fill "{Date}=[deposition date]"`

Every question is a heading. The heading level is its place in the outline: `#` for a topic (I.), `##` for a question (A.), `###` for a follow-up (1.), then `####`, `#####`, and `######` for deeper follow-ups (a., i., bullet). Do not use body text, bullets, or numbered lists; the template has no styles for them. Do not type outline numbers.

Exhibit and document references go on `>` lines, which convert to the template's shaded box. Put the title on one line and the Bates number on the next. Put each quoted passage from an exhibit in a box of its own. Questions about the exhibit follow as headings, one level below the question the box belongs to.

Attorney notes go at the end of the question they concern, in italic brackets: `*[RFP No. 4 asked for this]*`.

## Document Loading

Before drafting, search the case working directory for:
1. Case analysis files (master summary, claims and elements, chronology)
2. Pleadings (complaint, answer, discovery requests and responses)
3. Document productions relevant to the deponent (check for Bates-numbered documents)
4. Prior deposition transcripts
5. Subpoena and document requests directed to the deponent
6. Consultant or expert reports relevant to this witness

## Information Gathering

Before drafting, gather essential information through focused questions:

### Case Context
- Case name, number, and court
- Deposition date and format (in-person or remote)
- Deponent identity (corporate representative, individual, third party)
- Relationship between deponent and parties

### Document Status
- Has the deponent produced documents in response to subpoena or discovery?
- If so, what documents and Bates ranges?
- What documents remain outstanding?
- Are there documents from other sources (e.g., opposing party's production) relevant to this witness?

### Technical/Subject Matter Details
- What specific products, services, or conduct is at issue?
- What technical details or terminology should the outline address?
- Are there consultant or expert findings that inform questioning?

### Key Facts
- What are the key facts to establish?
- What are the elements of causes of action that we need to develop factual support for?
- What are the elements of defenses we need to develop facts to defeat?
- If the case is a class action, what class certification requirements do we need to develop facts to support?

### Strategic Considerations
- Are there related cases where company-wide (vs. client-specific) information would be valuable?
- What is the desired class period or scope?
- Should certain dates or evidence be withheld to avoid telegraphing the investigation?

## Outline Structure

Organize deposition outlines in this sequence:

### Introduction and Background
- Witness identification (name, title, employer)
- Employment history and positions held during relevant period
- Education and prior deposition experience
- Deposition preparation (documents reviewed, persons consulted, materials brought)

### Corporate Structure (for entity depositions)
- Corporate relationships and organizational structure
- Acquisitions, mergers, or name changes
- Witness's authority to speak for the entity

### Business Relationship
- Nature and duration of relationship with relevant parties
- Key contacts and account representatives
- Contractual agreements (and production status)

### Product/Service Details
- Description of product or service at issue
- How it was implemented or configured
- What information was collected, stored, or transmitted

### Subject Matter Sections
- Organize by topic, starting broad then drilling down
- Begin with general knowledge questions before specific details
- Reserve specific dates, identifiers, or evidence for impeachment

### Document Production
- Status of production in response to subpoena
- Identify specific outstanding requests by number
- Establish what documents exist and why they haven't been produced
- Lay foundation for motion to compel if necessary

### Conclusion
- Summarize key admissions
- Reserve rights to reconvene based on subsequent production

## Question Drafting Principles

### Start Broad, Then Narrow
Ask about general company policies before drilling into specific implementations.

Example progression:
- "Does the vendor use tracking technologies on client webpages?" (general)
- "What tracking technologies does the vendor use?" (still general)
- "Was Google Analytics installed on the hospital's pages?" (specific)
- "What was the Google Analytics Property ID?" (very specific)

### Avoid Leading with Investigation Details
Do not reveal specific dates, identifiers, or findings from consultant investigations in early questions. Reserve specific evidence for impeachment if the witness's testimony conflicts.

Wrong approach:
> "Google Analytics property UA-0000000-0 was installed on the hospital's pages from January 1, 2022 until it was removed in March 2022, correct?"

Correct approach:
> "Was Google Analytics installed on the hospital's pages?"
> "During what time period was Google Analytics installed?"
> "What was the Google Analytics Property ID?"

### Use Sub-Questions for Follow-Up
```markdown
## Was any of this information stored by the vendor?

### Where was it stored?

### For how long was it retained?
```

### Exhaust Witness's Knowledge
- Ask about lists of known possibilities. At the end, ask "What else"?
- Ask who at the company would be most knowledgeable on particular topics.
- Ask where documents are located.
- Ask how witness would go about getting information if he needed to.

### Include Exhibit References
Mark where exhibits should be introduced with placeholder references:
```markdown
> Vendor Homepage
> DEFENDANT000304

### Do you recognize this webpage?
```

Quote relevant text from key documents in its own `>` box, with the Bates cite.

### Add Internal Notes
Use italicized bracketed notes for attorney reference. Notes sit at the end of the question heading; never put them on a line of their own.
```markdown
*[Consultant identified: UA-0000000-0 for Universal Analytics; G-XXXXXXXXXX for GA4]*
*[Document Request No. 1 asked for this]*
*[If not produced, note for motion to compel]*
```

## Potential Exhibits Section

Conclude every outline with a list of potential exhibits. This section is `# Potential Exhibits`, with each exhibit as a `##` heading.
```markdown
# Potential Exhibits

## Subpoena dated [date]

## Attachment to Subpoena (Document Requests)

## [Specific document, e.g., Internet Archive screenshot]

## Any documents witness brings to deposition

## Any documents produced by deponent prior to or at deposition

## [Contract/Agreement] (if produced)

## [Other specific documents referenced in outline]
```

## Class Action Considerations

When the deposition supports class certification or damages:
- Ask whether appointment/transaction counts represent unique individuals or total events
- Establish that the same practices applied across all facilities, products, or time periods
- Seek company-wide policy information valuable for related cases
- Frame timeline questions to establish the longest supportable class period
- Confirm that the same technologies, configurations, or practices applied uniformly
