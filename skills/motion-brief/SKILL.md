---
name: motion-brief
description: Draft high-quality legal motion briefs with strategic positioning, proper citation formatting, and persuasive argument structure. Use for motions for summary judgment, motions to dismiss, motions for leave to amend, motions to compel, or any affirmative legal argument document requiring strategic framing, burden-setting, and proactive positioning.
---

# Motion Brief Writing Skill

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

## Overview
This skill enables drafting of high-quality legal motion briefs with strategic positioning, proper citation formatting, and persuasive argument structure. Motion briefs are affirmative documents that set the legal and factual framework for relief.

## How This Skill Is Used

Briefs are drafted under the draft-brief protocol: local-rule check, outline, counsel's approval, then section-by-section drafting with critic review. This file supplies the rules for one brief type within that protocol. If this skill was triggered directly by a request to draft a brief, load `bartlebot:draft-brief` first and follow it. Do not draft a brief from this file alone.

## Document Loading

Before drafting, load and review all relevant case documents from the working directory:
1. Case analysis files (master summary, claims and elements, chronology, legal issues)
2. The complaint, answer, and any relevant amended pleadings
3. Relevant discovery materials and evidence
4. Existing case summaries of key authorities
5. The shared references in the plugin-root `references/brief-writing/` directory (conventions, exemplars, citation formats) and this skill's model brief

## Shared Drafting Standards

Voice, introductions, statement of facts, headings, use of authorities, sentence-level style, citation form, quotation rules, banned phrases, transitions, Markdown markup, and the Westlaw retrieval format all live in the plugin-root `references/brief-writing/brief-writing-conventions.md`, which controls where this file differs. Read it, `gold-standard-exemplars.md`, and `brief-review-checklist.md` before drafting. From this skill's base directory, that folder is `../../references/brief-writing/`; read each file in full.

## Core Strategic Principles

### 1. Affirmative Positioning
- **Focus on reasons why we should win** - Show why the Court should rule for us
- **Frame the legal standard favorably** - Set out how the Standard of Review benefits us
- **Avoid defensive positioning** - Do not anticipate the other side's arguments unless absolutely necessary (footnote or couple sentences max)
- **Look for multiple grounds for relief** - If we have multiple ways to win, emphasize that each alternative provides a "separate, independent ground" for ruling in our favor

### 2. Legal Framework Control

Distinguish sharply between two different concepts that are often confused:

- **Standard of Review** (the decisional framework): This covers both (a) the appellate standard of review (e.g., abuse of discretion, de novo, clear error, substantial evidence) and (b) the procedural-posture framing for this stage of the case (e.g., "the Court must accept well-pleaded allegations as true at the pleading stage," "all reasonable inferences must be drawn in favor of the non-movant on summary judgment," "the court generally cannot consider extrinsic evidence outside the four corners of the pleading"). Both belong in the "Standard of Review" section. Frame favorably for our side.
  - Example (motion to stay, Ninth Circuit): *Dependable Highway Express, Inc. v. Navigators Ins. Co.*, 498 F.3d 1059, 1066 (9th Cir. 2007) ("We review a district court's decision to stay proceedings for abuse of discretion.").
  - Emphasize elements that benefit us; do not mention elements that benefit the other side.
- **Legal Test for the Relief Requested** (the substantive test): The elements, factors, or showing the movant must make to obtain the relief — e.g., the *Landis* three-factor test for a stay, the Rule 24(a)(2) four-part test for intervention as of right, the Rule 56 material-fact standard for summary judgment. This belongs at the **beginning of the relevant Argument and Authorities section** — not in the Standard of Review section.
  - Set out the test in detail and cite controlling authority.
  - State clearly whether each element must be met or whether each element presents an independent ground for relief.
  - Show step by step how we meet each factor with citations to evidence or case law.
  - Emphasize how opponent fails to meet key elements.
- **Burden of Proof**: Identify and show why we meet it. Address burden alongside the legal test in the Argument and Authorities section.

### 3. Authority and Evidence Strategy
- **Cite authority for every key proposition** - a case, statute, or record evidence; one well-chosen authority with an explanatory parenthetical is better than a string
- **Use parentheticals** - Include a parenthetical after the citation explaining the case's relevance
- **Begin parentheticals with gerund** - Each parenthetical should begin with (in order of preference) "holding" "finding," or "noting"
- **Use placeholders** when specific documents not available: "({cite})", "({find authority})", "({cite statute})"
- **NEVER INVENT AUTHORITY**: Always use a placeholder if you do not have a specific case or piece of evidence. Don't ever cite to something you remember but don't have direct access to.
- **Cite specific rules** - Cite the forum's rule by number, e.g., "Fed. R. Civ. P. 15(a)(2)" or, in California state court, "California Rule of Court 3.1324(b)"
- **Reference procedural requirements** - Show understanding of technical requirements

## Document Structure

### Required Sections and Markdown Formatting

#### 1. Introduction (Level 1 "#" Heading: "Introduction")
- **Purpose**: Measured, professional, confident tone
- **Content Requirements**:
  - Summarize key reasons we should win
  - Weave story of the case into legal principles
  - Emphasize fairness of our position
  - Cite only most important cases or statutes
- **Length**: Brief but comprehensive
- **Tone**: Confident and declarative

**Example Opening**: "This Court should grant Plaintiff's motion for summary judgment because the undisputed evidence establishes [legal conclusion] as a matter of law under [controlling standard]."

#### 2. Standard of Review (Level 1 "#" Heading: "Standard of Review")
- **Heading**: Always titled exactly "Standard of Review" — no variations
- **Scope**: This section covers the **decisional framework** governing the Court's ruling: (a) the appellate standard of review (e.g., abuse of discretion, de novo, clear error, substantial evidence) and (b) the procedural-posture framing for this stage of the case (e.g., "the Court must accept well-pleaded allegations as true at the pleading stage," "all reasonable inferences must be drawn in favor of the non-movant on summary judgment"). It does **not** contain the substantive legal test, elements, factors, or burden of proof for the relief requested — those belong at the beginning of the Argument and Authorities section.
- **Include in every brief** unless the standard is truly undisputed and unremarkable
- **Tone**: Brief and non-argumentative — but frame favorably for our side
- **Content**: State the applicable standard(s), cite controlling authority, and include short parentheticals quoting the key language
- **Example (motion to stay)**: "A district court's decision to stay proceedings is reviewed for abuse of discretion. *Dependable Highway Express, Inc. v. Navigators Ins. Co.*, 498 F.3d 1059, 1066 (9th Cir. 2007) ("We review a district court's decision to stay proceedings for abuse of discretion.")."
- **Common error to avoid**: Do not conflate Standard of Review with the substantive legal test. "We review for abuse of discretion" and "the court must accept well-pleaded allegations as true" are both Standard of Review; "the *Landis* factors are (1) … (2) … (3) …" or "plaintiff must plead facts that give rise to a plausible claim" are substantive legal tests and go in Argument and Authorities.

#### 3. Factual/Procedural Background (Level 1 "#" Heading - if relevant)
- **Approach**: Focused and straightforward
- **Content**: Focus on facts relevant to argument section
- **Strategy**: Tell story showing fairness of our position
- **Limitation**: Don't argue legal conclusions - save for argument section

#### 4. Argument and Authorities (Level 1 "#" Heading: "Argument and Authorities")
- **This is the standard Level 1 heading** — use "Argument and Authorities" exactly, not "Argument," "Legal Argument," or other variations
- **Lead with the substantive legal test** for the relief requested. Set out the test, cite controlling authority, identify the elements or factors, and identify the burden of proof. This is the proper home for the *Landis* factors, the Rule 24(a)(2) test, the Rule 56 standard, and the like — not the Standard of Review section.
- **Structure**: Level 2 "##" headings for each major argument point
- **Heading Style**: Argumentative, action-oriented language stating why Court should rule for us
- **Subheadings**: Level 3 "###" headings to break up argument points (2+ separate points)
- **Flow**: State the legal test → begin each major argument with confident statement → show why we win → cite and apply authority → attack opponent's weaknesses → conclude why Court should rule for us

#### 5. Conclusion (Level 1 "#" Heading: "Conclusion")
- **Length**: Extremely brief - ONE SENTENCE
- **Content**: State clearly the ruling you want
- **Example**: "For the reasons stated above, the Court should grant Plaintiff's motion for summary judgment."

### Formatting Requirements
See "Markdown markup for drafts" and the heading rules in `brief-writing-conventions.md`: Markdown heading levels only (no typed numbers or letters), argumentative full-sentence headings with a period, sentence capitalization (topic labels use headline style; see word-document-conventions.md), active voice, "because" where it adds specificity.

## Section Patterns

Per-section drafting patterns for this brief type. When drafting a section (draft-brief Step 7), apply the pattern for that section type and paste that pattern into the Conventions Critic's prompt; the critic does not read this file or the full conventions.

### Citation Strategies (Argument and Authorities)

1. **Lead with strongest authority:** Put the most favorable case or statute first
2. **Don't make up authorities:** Cite only the authorities cited in the pleadings or provided in the case files. For any other legal principle, leave a `{cite}` or `{Find Authority - [specific topic]}` placeholder. A placeholder to be filled in later is always better than a citation that may be wrong.
3. **Use signals effectively:**
   - "See" if the case cited does not directly support the proposition
   - "See also" for additional support
   - "Cf." for distinguishable authority
4. **Parenthetical explanations:** Always explain why the case supports your point.
   - Start each parenthetical with a verb ending in -ing indicating the procedural context such as "reversing," "holding," or "finding."
   - Use parentheticals to show (in order of preference) (1) when a court was reversed on appeal for doing what your opponent is asking the court to do; (2) held to the contrary of the legal position your opponent is advocating; (3) found facts contrary to the factual position your opponent is advocating

### Argument Development Patterns

#### Legal Test Application
For each element of applicable legal test:

1. **State the Legal Rule**
   - Cite controlling authority
   - Quote relevant language
2. **Apply Law to Facts**
   - Use undisputed facts
   - Draw clear logical connections
   - Cite one to three key cases with parenthetical citations showing relevance
   - Explain relevance of one key case if facts are on point
   - Don't address counterarguments preemptively unless our position has an obvious weakness
3. **Conclude the Element**
   - State conclusion clearly
   - Explain why conclusion follows

#### Authority Hierarchy
1. **Controlling Authority** (same jurisdiction, higher court)
2. **Persuasive Authority** (other jurisdictions, same level)
3. **Secondary Authority** (legal encyclopedias, law review)

### Statutory Analysis Approach
- **Primary argument**: Plain language of statute supports our position
- **Secondary argument**: Our position furthers statute's purpose or intent
- **Policy support**: Show why rule promotes judicial economy or fairness

### Common Motion Types

#### Summary Judgment Motions
- **Standard**: No genuine issue of material fact
- **Strategy**: Emphasize undisputed facts
- **Focus**: Legal conclusions from established facts

#### Motions to Dismiss
- **Standard**: Failure to state a claim
- **Strategy**: Accept facts as alleged
- **Focus**: Legal sufficiency of allegations

#### Discovery Motions
- **Standard**: Good cause or proportionality
- **Strategy**: Demonstrate necessity and scope
- **Focus**: Relevance and burden balance

## Quality Control Checklist

### Structural Review
- [ ] Clear introduction with relief sought
- [ ] Comprehensive factual background
- [ ] Appropriate legal standards section
- [ ] Logical argument organization
- [ ] Specific conclusion/prayer

### Legal Analysis
- [ ] Each argument has supporting authority
- [ ] Legal tests applied systematically
- [ ] Authority cited properly
- [ ] Facts support legal conclusions

### Technical Requirements
- [ ] Proper citation format throughout
- [ ] Record citations for all facts
- [ ] Consistent formatting and style
- [ ] Professional tone maintained
- [ ] Page/word limits observed

### Strategic Effectiveness
- [ ] Strongest arguments presented first
- [ ] Legal framework favorable to position
- [ ] Factual narrative supports arguments
- [ ] Confident but measured tone

## Reference Materials

Shared brief-writing references live at the plugin root in `references/brief-writing/` (one copy for all three brief skills):
- **`brief-writing-conventions.md`** — firm-wide voice, structure, and citation conventions; apply to every brief. Where this file and the conventions differ, the conventions control.
- **`gold-standard-exemplars.md`** — passages from government briefs that exemplify the conventions
- **`brief-review-checklist.md`** — the section-by-section review questions the critics and the QC pass apply
- **`basic_citation_formats.pdf`** — Bluebook and California Style Manual comparison chart (for California state-court filings; other states' manuals are not covered)

This skill's own `references/` directory holds the **model brief** (`motion_example.md`) demonstrating proper structure and argument development.

Read the conventions and the exemplars before drafting. Read the model brief only when the firm has no `_system/brief-style-exemplars.md` or counsel asks for it.
