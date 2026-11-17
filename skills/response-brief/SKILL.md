---
name: response-brief
description: Draft effective legal response and opposition briefs that systematically dismantle opponent arguments while maintaining strategic positioning. Use for oppositions to motions to dismiss, responses to demurrers, responses to summary judgment motions, or any defensive legal argument document requiring counter-argument strategies, authority distinction, and burden-shifting.
---

# Response Brief Writing Skill

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

## Overview
This skill enables drafting of effective legal response and opposition briefs that systematically dismantle opponent arguments while maintaining strategic positioning. Response briefs are defensive documents that must shift burdens back to movants while establishing genuine disputes.

## How This Skill Is Used

Briefs are drafted under the draft-brief protocol: local-rule check, outline, counsel's approval, then section-by-section drafting with critic review. This file supplies the rules for one brief type within that protocol. If this skill was triggered directly by a request to draft a brief, load `bartlebot:draft-brief` first and follow it. Do not draft a brief from this file alone.

## Document Loading

Before drafting, load and review all relevant case documents from the working directory:
1. **The opponent's motion or brief** — This is the primary document you are responding to. Read it completely.
2. Case analysis files (master summary, claims and elements, chronology, legal issues)
3. The complaint, answer, and any relevant amended pleadings
4. Relevant discovery materials and evidence
5. Existing case summaries of key authorities
6. The shared references in the plugin-root `references/brief-writing/` directory (conventions, exemplars, citation formats) and this skill's model brief

## Shared Drafting Standards

Voice, introductions, statement of facts, headings, use of authorities, sentence-level style, citation form, quotation rules, banned phrases, transitions, Markdown markup, and the Westlaw retrieval format all live in the plugin-root `references/brief-writing/brief-writing-conventions.md`, which controls where this file differs. Read it, `gold-standard-exemplars.md`, and `brief-review-checklist.md` before drafting. From this skill's base directory, that folder is `../../references/brief-writing/`; read each file in full.

## Pre-Drafting Checklist

Before beginning to draft, create a comprehensive list of every argument the opponent makes that requires a response. This ensures no important argument goes unanswered.

### Steps:
1. **Catalog opponent's arguments**: Read the opponent's brief and list every distinct argument, sub-argument, and factual assertion that supports their position
2. **Identify opponent's key authorities**: List each case, statute, or other authority the opponent relies on. Note which are most critical to their position
3. **Plan responses**: For each argument, note the planned response strategy (distinguish, counter with authority, challenge factual basis, show irrelevance, etc.)
4. **Identify needed materials**: For each of the opponent's key authorities, confirm whether you have a copy. If not, request copies using the Westlaw retrieval format above, or note that {find authority} placeholders will be needed
5. **Identify contrary authority**: For each of the opponent's key cases, identify authority that undermines, limits, or contradicts it
6. **Catalog the opponent's vocabulary**: List the defined terms, coinages, labels, and characterizations the opponent uses for the disputed facts, orders, and arguments. For each, decide our own term, one that frames the thing our way and is accurate. Do not carry the opponent's terms into our brief; where one must be mentioned, quote and attribute it
7. **Confirm standard of review**: Identify the applicable procedural posture and standard of review, and confirm that all planned arguments are framed appropriately for that standard

## Core Strategic Principles

### 1. Defensive with Offensive Elements
- **Avoid defensive positioning** - Don't just respond; affirmatively argue your position
- **Reframe issues** - Take control of how issues are characterized
- **Stay offensive** - Even in response briefs, advance your arguments
- **Address opponent's arguments systematically** but maintain initiative
- **Shift burdens back to movant** - Show they haven't met their burden
- **Establish genuine disputes of material fact** for summary judgment opposition

### 2. Authority Challenge Strategy
- **Focus on lack of authority**: "[Opponent] has not cited and cannot cite a single case"
- **Distinguish contrary authority**: Explain why facts of this case are different
- **Cite or distinguish opponent's key cases**: For each key case the opponent relies on, either distinguish it on the facts or cite contrary authority that undermines it
- **Check for mischaracterization**: Compare cited authority to what opponent says about it
  - Point out if misleading (use "misstate" NOT "misrepresent")
  - Be respectful but firm
- **Don't attack courts' reasoning** unless absolutely necessary
- **Distinguishing unfavorable cases formula**:
  - Acknowledge the case → Identify key factual differences → Explain why it doesn't apply
- **Expose selective citation**: When the opponent cites a case but omits a material development (e.g., reversal on appeal, subsequent contrary ruling in the same case, key limiting language), point out the omission directly. This is more effective than merely distinguishing the case --- it undermines the opponent's credibility on that point. Use measured language: "[Opponent] fails to inform the Court that ..." or "[Opponent] neglects to cite ..."

### 3. Burden-Shifting and Standards Control
- **Frame standards favorably** - Emphasize protective standards for non-movant
- **Highlight movant's burden** - Show specific requirements they must meet
- **Procedural posture emphasis** - "pleading stage," "summary judgment stage"
- **Legal test application** - Show step by step how opponent fails each factor
- **Emphasize independent grounds** - If opponent must show every factor to win, explain that each factor not met is a separate and independent ground for denial

### 4. Standard of Review Awareness

The "Standard of Review" section (see Document Structure below) is where the decisional framework governing the Court's ruling is stated. That framework has two components: (1) the appellate standard of review (e.g., abuse of discretion, de novo, clear error, substantial evidence) and (2) the procedural-posture framing for this stage of the case (set out below). Both belong in the Standard of Review section. The substantive legal test for the relief at issue — the elements or factors the movant must show — belongs at the beginning of the Argument and Authorities section, not in Standard of Review.

- **Keep the applicable standard of review in mind at all times** when framing arguments
- **Motion to dismiss / demurrer**: The court must accept well-pleaded factual allegations as true. Do NOT argue that "evidence proves" --- instead, argue that the complaint "alleges," "pleads," or "states" the relevant facts. The court generally cannot consider extrinsic evidence outside the four corners of the pleading absent proper judicial notice --- if the opponent cites or relies on documents not properly before the Court (e.g., references to website content without RJN, characterizations of documents not attached as exhibits), challenge this as a procedural deficiency.
- **Summary judgment**: Argue that genuine disputes of material fact exist and that all reasonable inferences must be drawn in the non-movant's favor. The rules of evidence apply --- challenge the admissibility of the opponent's evidence where appropriate (foundation, authentication, hearsay, best evidence).
- **Discovery motions**: Frame arguments around relevance, proportionality, burden, and good cause

### 5. Merits First; Fallbacks Framed as Merits

- **Lead with the merits.** Preservation, waiver, and abandonment arguments are fallbacks; over-weighting them signals doubt about the merits. Exception: a preservation argument may lead where the opponent's position below flatly contradicts its position on review (e.g., arguing below that two states' laws are "essentially the same," then arguing on review that they are "quite different").
- **Frame silence as a merits point, not a waiver point.** Where the opponent asserts a conclusion but never explains it, say so as a merits argument: "[Opponent] never explains why—because no explanation is possible consistent with the contract's plain language and the case law."

## Document Structure

### Required Sections and Markdown Formatting

#### 1. Introduction (Level 1 "#" Heading: "Introduction")
- **Target 1--2 pages for most briefs.** The introduction should be tight and purposeful. Open by framing the dispute factually --- tell the reader what the case is about and why the opponent's characterization is wrong. Then preview the weight of authority and state why the motion should be denied. Do not include detailed case analysis or extended case-history walkthroughs --- save those for the argument sections. The introduction should make the reader want to rule for us before they reach the argument.
- Challenge opponent's characterization
- Summarize key reasons we should win
- Measured, professional, confident tone

#### 2. Statement of Facts (Level 1 "#" Heading) --- *include when appropriate*
- **Include** when the facts are complex, disputed, or need to be established as a coherent narrative before the argument (e.g., summary judgment oppositions, responses involving extensive record evidence, cases with a complicated procedural history).
- **Omit** when page limits are tight and the relevant facts can be more efficiently woven into each argument section (e.g., oppositions to a motion to dismiss or demurrer, where the "facts" are complaint allegations that naturally pair with specific claims). When omitting, ensure each argument section establishes the necessary factual foundation before applying the law.
- When included: present facts most favorable to our position. If opposing summary judgment, emphasize disputes and inconsistencies. Keep the tone focused and straightforward.

#### 3. Standard of Review (Level 1 "#" Heading: "Standard of Review")
- **Heading**: Always titled exactly "Standard of Review" — no variations
- **Scope**: This section covers the **decisional framework** governing the Court's ruling: (a) the appellate standard of review (e.g., abuse of discretion, de novo, clear error, substantial evidence) and (b) the procedural-posture framing for this stage of the case (e.g., "the Court must accept well-pleaded allegations as true at the pleading stage," "all reasonable inferences must be drawn in favor of the non-movant on summary judgment"). It does **not** contain the substantive legal test, elements, factors, or burden of proof for the relief at issue — those belong at the beginning of the Argument and Authorities section.
- **Include in every brief** unless the standard is truly undisputed and unremarkable
- **Keep to 2--4 sentences.** State the standard, cite the authority, and note the key protective principle. This section should not exceed one short paragraph.
- **Tone**: Brief and non-argumentative — but frame favorably for our side (e.g., emphasize protective standards for non-movant)
- **Content**: State the applicable standard(s), cite controlling authority, and include short parentheticals quoting the key language
- Save argumentative deployment of the standard for the Argument sections, where it can be applied to specific cases (e.g., distinguishing a federal case that applied a more demanding standard). Do not use the Standard of Review section to make arguments.
- **Common error to avoid**: Do not conflate Standard of Review with the substantive legal test. "We review for abuse of discretion" and "the court must accept well-pleaded allegations as true" are both Standard of Review; "the *Landis* factors are (1) … (2) … (3) …" or "plaintiff must plead facts that give rise to a plausible claim" are substantive legal tests and go in Argument and Authorities.

#### 4. Argument and Authorities (Level 1 "#" Heading: "Argument and Authorities")
- **This is the standard Level 1 heading** — use "Argument and Authorities" exactly, not "Argument," "Legal Argument," or other variations
- Level 2 "##" headings for each major argument point
- **Lead with affirmative framing**: Begin each major argument section by explaining why the Court should rule for us --- not by summarizing or restating the opponent's argument
  - **WRONG**: "Defendants argue that Plaintiffs have not pled that specific medical information was shared. This argument fails."
  - **RIGHT**: "The Court should deny Defendants' motion to dismiss Plaintiffs' medical-privacy claim because Plaintiffs have pled that their medical information was disclosed without authorization."
- **Flow**: State why the Court should rule for us → cite and apply authority → address opponent's specific errors → conclude
- **Be Comprehensive**: Address each opponent argument --- cross-check against pre-draft inventory

#### 5. Conclusion (Level 1 "#" Heading: "Conclusion")
- ONE SENTENCE
- State clearly the ruling you want

### Formatting Requirements
See "Markdown markup for drafts" and the heading rules in `brief-writing-conventions.md`.

## Appellate Answer Briefs

When the response brief is an appellate answer brief, the following rules supplement the Document Structure section:

### Standard of Review
- An appellate answer brief contains ONE Standard of Review section, placed before the Argument — not per-point standards.
- Keep it non-argumentative. A characterization dispute that affects the standard (e.g., whether the order on review is an injunction) belongs in the argument section; the Standard of Review may note the dispute in one neutral sentence with a cross-reference.
- Include a sentence or two, supported by authority and record citations, explaining why the asserted standard applies (e.g., why the order under review is an exercise of the court's discretionary power).

### Summary of Argument
- Orient the reader first: which orders are on review, what the counts cover, and what the court is asked to do — so each legal argument fits into the issues to be decided.
- Group secondary refutations under a common theme rather than itemizing them.
- Use orienting transitions between issues: "Affirming the money judgment does not end this appeal, because . . ."

### Readability
- Human readers cannot hold many ideas at once. Introduce concepts before using them; one logical step per paragraph, with signposting and transitions.
- Repeat a table or chart with new emphasis at the point of relevance rather than front-loading all detail.

## Section Patterns

Per-section drafting patterns for this brief type. When drafting a section (draft-brief Step 7), apply the pattern for that section type and paste that pattern into the Conventions Critic's prompt; the critic does not read this file or the full conventions.

### Response Strategy Patterns

#### For Each Opponent Argument:

1. **Lead with Affirmative Framing**
   - State in a single sentence why the Court should reject the opponent's argument
   - Never restate or summarize the opponent's arguments. Every sentence should be written from our perspective, with our framing. Do not give the opponent's argument additional airtime.
   - Elaborate with case distinctions and record citations
2. **Show Why Opponent is Wrong**
   - Highlight logical gaps or assumptions
   - Note burden allocation
3. **Challenge Legal Framework**
   - Distinguish cited authority
   - Present alternative legal interpretations
   - Cite controlling authority; quote relevant language
   - Apply law to facts using language appropriate to the procedural posture
4. **Distinguish or Counter Opponent's Key Cases**
   - For each key case, either distinguish it or cite contrary authority
   - If you do not have a copy, request it or leave a {cite} placeholder
5. **Conclude the Challenge**
   - State why argument fails

#### Addressing Opponent Arguments Without Restating Them

Never open a paragraph or section by summarizing the opponent's argument. Every sentence should advance *our* position. When referencing the opponent's argument is necessary for context, subordinate it syntactically so our framing controls the sentence.

**Instead of:**
- "[Opponent] argues that Plaintiffs have not pled reliance. This argument fails."
- "[Opponent] contends that tracking pixels are not pen registers."

**Use:**
- "This Court should reject [Opponent's] argument that ..." — directs the Court to act
- "Contrary to [Opponent's] argument that ..." — subordinates opponent's position to a dependent clause
- "Numerous courts have rejected [Opponent's] argument that ..." — frames the opponent as the outlier
- "Courts have uniformly rejected the argument [Opponent] attempts to make that ..." — weight-of-authority framing
- "[Opponent's] [injury/standing/reliance] argument merely rehashes its flawed arguments refuted above. (See *supra* Section {__}.)" — cross-reference and dismiss

#### Authority Distinction Techniques

**Critical principle: Distinguish on material difference, not by satisfying the adverse test.** When distinguishing an unfavorable case, identify the single fact that makes the other case most materially different from ours. Frame the adverse case narrowly --- what it was actually about --- and explain why it does not reach our facts. Do NOT argue that our case's facts would satisfy the adverse case's legal test. Engaging with the adverse test on its own terms implicitly adopts that framework, which can create an unnecessarily high factual bar at the merits stage.

- **RIGHT**: "*Eisenhower* addressed the narrow question of whether a patient roster --- a simple list of names --- constitutes protected 'medical information.' The Court of Appeals in no way exempted substantive information about medical condition searches from CMIA protection."
- **WRONG**: "Unlike in *Eisenhower*, the information here satisfies the CMIA's definition of 'medical information' because it relates to patients' physical conditions and treatment." (This implicitly adopts *Eisenhower*'s framework and may set a higher bar than the law requires.)

**Distinction methods:**
- **Factual Distinction**: "Unlike in *Case*, where [key material difference], here [different facts]"
- **Narrow Framing**: "*Case* addressed the narrow question of [narrow issue]." --- confine the adverse holding to its facts
- **Procedural Distinction**: "The court in *Case* addressed [different procedural posture]"
- **Jurisdictional Distinction**: "The *Case* court applied [different state law/standard]"
- **Temporal Distinction**: "*Case* predates [subsequent legal development]"

#### Triaging Opponent's Authorities

Not every case the opponent cites deserves a detailed response. Triage authorities into three tiers:

1. **Tier 1 --- Full Treatment (2--3 cases max)**: The opponent's strongest, most on-point authorities. Distinguish these in detail with specific factual or procedural differences. These are the cases that could actually matter to the Court.

2. **Tier 2 --- Brief Grouped Dismissal**: Weaker authorities that share a common deficiency. Handle in a single sentence or short paragraph: "[Party's] remaining citations are equally unavailing." Or: "[Party's] remaining authorities---*Case A*, *Case B*, and *Case C*---each involved [shared deficiency that distinguishes them]."

3. **Tier 3 --- Wholesale Dismissal**: Unpublished orders, out-of-jurisdiction trial court rulings, or clearly inapposite authorities. Dismiss in a sentence, citing the forum's citation rule: "The [Case A] and [Case B] orders are unpublished and not citable. ({forum's rule, e.g., Cal. Rules of Court, rule 8.1115(a)})" Or note their threshold deficiency and move on without individual analysis.

**Default error to avoid**: Giving every case equal treatment. This wastes pages and implies that weak authorities are worth engaging with seriously. When the opponent cites eight cases, identify the two that matter and dispatch the rest efficiently.

### Footnote Usage (Argument and Authorities)

Use footnotes for procedural or evidentiary points that would interrupt the argument's flow but need to be preserved for the record:

- Objections to the opponent's reliance on evidence outside the four corners of the pleading (e.g., citing website content without proper judicial notice, referring to documents not attached as exhibits)
- Procedural deficiencies in the opponent's filings (e.g., failure to supply copies of cited documents, failure to request judicial notice)
- Technical legal points that support the argument but would break the narrative if included in the text

Keep footnotes short. If the point is important enough to be part of the argument, put it in the text. If it is a procedural objection that the Court should note without disrupting the flow, put it in a footnote.

## Quality Control Checklist

### Pre-Draft Argument Inventory
- [ ] Every distinct argument from opponent's brief catalogued
- [ ] Every argument has a planned response
- [ ] Opponent's key authorities identified
- [ ] Copies of key authorities obtained or requested (or placeholders noted)
- [ ] Contrary authority identified or placeholder noted
- [ ] Standard of review confirmed

### Strategic Review
- [ ] Each opponent argument addressed --- cross-check against inventory
- [ ] Argument sections lead with affirmative framing
- [ ] Burdens properly allocated and challenged
- [ ] Authority properly distinguished
- [ ] If opposing summary judgment, genuine factual disputes established

### Standard of Review Consistency
- [ ] All arguments framed consistently with applicable standard
- [ ] Pleading stage: language reflects that well-pleaded facts are accepted as true
- [ ] Summary judgment: language reflects genuine disputes and favorable inferences
- [ ] Procedural posture correctly referenced throughout

### Quotation Accuracy
- [ ] Every quotation verbatim from primary source
- [ ] No summaries placed in quotation marks
- [ ] Quotations verified against primary source where available

### Citation Completeness
- [ ] Every reference to a docket entry includes a citation (or {cite} placeholder)
- [ ] Every reference to a published opinion includes a citation (or {cite} placeholder)
- [ ] Case parentheticals follow the governing manual: parentheses in Bluebook briefs; square brackets in California Style Manual briefs; another state's manual's form where it governs

### Pre-Submission Editing Pass
Before presenting any draft section, perform the following editing pass:

1. **Tighten**: Eliminate unnecessary words and redundant sentences. If the same point can be made in fewer words, delete the excess. Cross-reference other sections of the brief rather than restating their contents.
2. **Lead with strength**: Confirm that each argument section opens with the strongest, most persuasive point stated in a single sentence.
3. **Reframe from our perspective**: Check every sentence for language that restates, summarizes, or concedes the opponent's position. Rewrite from our perspective. Every sentence should advance our argument.
4. **Credibility check**: Check every factual assertion and case characterization for accuracy. Flag any statement that could be attacked as inaccurate or misleading. A single obvious misstatement can destroy credibility --- it is better to say less than to overstate.

## Reference Materials

Shared brief-writing references live at the plugin root in `references/brief-writing/` (one copy for all three brief skills):
- **`brief-writing-conventions.md`** — firm-wide voice, structure, and citation conventions; apply to every brief. Where this file and the conventions differ, the conventions control.
- **`gold-standard-exemplars.md`** — passages from government briefs that exemplify the conventions
- **`brief-review-checklist.md`** — the section-by-section review questions the critics and the QC pass apply
- **`basic_citation_formats.pdf`** — Bluebook and California Style Manual comparison chart (for California state-court filings; other states' manuals are not covered)

This skill's own `references/` directory holds the **model brief** (`response_example.md`) demonstrating proper defensive-with-offensive positioning.

Read the conventions and the exemplars before drafting. Read the model brief only when the firm has no `_system/brief-style-exemplars.md` or counsel asks for it.
