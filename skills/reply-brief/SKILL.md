---
name: reply-brief
description: Draft effective legal reply briefs that maintain offensive positioning while strategically addressing opposition arguments. Use for replies in support of motions, final response documents, or any follow-up legal argument requiring strategic response to opposition arguments while maintaining offensive positioning and fighting on favorable ground.
---

# Reply Brief Writing Skill

## Overview
This skill enables drafting of effective legal reply briefs that maintain offensive positioning while strategically addressing opposition arguments. Reply briefs are final-word documents that must reinforce original arguments while exposing weaknesses in opponent responses.

## Document Loading

Before drafting, load and review all relevant case documents from the working directory:
1. **Your original motion or brief** — The motion you filed that prompted the opposition
2. **The opponent's opposition** — The brief you are replying to. Read it completely.
3. Case analysis files (master summary, claims and elements, chronology, legal issues)
4. Existing case summaries of key authorities
5. The shared references in the plugin-root `references/brief-writing/` directory (conventions, exemplars, citation formats) and this skill's model brief

## Shared Drafting Standards

Voice, introductions, statement of facts, headings, use of authorities, sentence-level style, citation form, quotation rules, banned phrases, transitions, Markdown markup, and the Westlaw retrieval format all live in the plugin-root `references/brief-writing/brief-writing-conventions.md`, which controls where this file differs. Read it, `gold-standard-exemplars.md`, and `brief-review-checklist.md` before drafting.

## Core Strategic Principles

### 1. Fight on Your Own Ground - Do Not Repeat Opposition Arguments
- **Avoid restating opponent's arguments**: Never say "{Opponent} argues that..."
  - Instead of: "Defendants argue X, but they are wrong because..."
  - Use: "The Court should reject Defendants' unsupported contention that..."
- **Reframe negatively**: "The Court should reject {opponent's} argument that..."
- **Or show failure**: "{Opponent} also fails to cite any caselaw supporting its contention that..."
- **Emphasize why they're wrong in same sentence** when referring to their arguments
- **Return focus to strongest original arguments**
- **Maintain initiative** despite responsive format

### 2. Strategic Analysis of Opposition
- **Analyze opponent's arguments**: Determine strongest arguments and identify effective responses
- **Note weak or misleading arguments**: Think about best ways to point out flaws
- **Identify concessions**: Note points opponents have conceded and explain significance
  - Make a list of factual or legal concessions
  - Think about how these concessions help our arguments
- **Check for misstatements**: Determine if opponent misstated or mischaracterized facts or authorities
- **Reorganize if needed**: If opponent emphasized less important arguments, reorder reply to reflect proper importance

### 3. Exploit Opposition Weaknesses
- **Highlight concessions made in opposition**
  - Lead with concessions in key argument sections
  - "This concession is fatal to Defendants' [argument] because..."
  - "Defendants' admission that [X] establishes [legal conclusion]"
  - Return to key concessions throughout the brief for maximum impact
- **Expose logical inconsistencies**
- **Challenge factual characterizations** professionally
- **Demonstrate burden failures**
- **Attack credibility** in restrained, professional tone when they misstate facts or authorities

### 4. Final Word Advantage Techniques
- **Leave court with strongest impression** of your arguments
- **Avoid overreaching or new arguments** - stay within proper reply scope

## Document Structure

### Required Sections and Markdown Formatting

#### 1. Introduction (Level 1 "#" Heading: "Introduction")
- Reframe dispute and highlight opposition failures
- Summarize key reasons we should win
- Highlight opposition's key concessions
- Reinforce legal standard
- Measured, professional, confident tone

#### 2. Argument and Authorities (Level 1 "#" Heading: "Argument and Authorities")
- **This is the standard Level 1 heading** — use "Argument and Authorities" exactly, not "Argument," "Legal Argument," or other variations
- Level 2 "##" headings for each major argument point
- Argumentative headings stating why Court should rule for us
- Address all opposition points
- **Strongest points first**
  - Start with the argument we are most likely to win
  - Save weaker arguments for the end
  - Return to core themes throughout
- **Flow**: Confident statement → show why we win → cite and apply authority → attack opponent's weaknesses → conclude

#### 3. Conclusion (Level 1 "#" Heading: "Conclusion")
- ONE SENTENCE
- State clearly the ruling you want

### Formatting Requirements
See "Markdown markup for drafts" and the heading rules in `brief-writing-conventions.md`.

## Section Patterns (loaded per section, not up front)

The per-section drafting patterns for this brief type live in this skill's `references/section-patterns.md`. Do not load that file in Phase 1. When drafting a section (draft-brief Step 7), read only the pattern headed for that section type and paste it into the Conventions Critic's prompt; the critic does not read this SKILL.md or the full conventions.

## Quality Control Checklist

### Strategic Review
- [ ] Focus maintained on strongest original arguments
- [ ] Opposition concessions identified and exploited
- [ ] Final word advantage maximized

### Content Analysis
- [ ] No new arguments introduced inappropriately
- [ ] Opposition mischaracterizations corrected
- [ ] Authority properly distinguished or reinforced
- [ ] Factual record accurately represented
- [ ] Burden allocation maintained

### Technical Requirements
- [ ] Proper citation format throughout
- [ ] Professional tone maintained
- [ ] Logical flow and organization
- [ ] Page/word limits observed
- [ ] References to original brief included

## Reference Materials

Shared brief-writing references live at the plugin root in `references/brief-writing/` (one copy for all three brief skills):
- **`brief-writing-conventions.md`** — firm-wide voice, structure, and citation conventions; apply to every brief. Where this file and the conventions differ, the conventions control.
- **`gold-standard-exemplars.md`** — counsel-edited paragraphs that exemplify the conventions
- **`brief-review-checklist.md`** — the section-by-section review questions the critics and the QC pass apply
- **`basic_citation_formats.pdf`** — Bluebook and California Style Manual comparison chart (for California state-court filings; other states' manuals are not covered)

This skill's own `references/` directory holds the **model brief** (`reply_example.pdf`) demonstrating "fight on your own ground" technique.

Read the conventions, the exemplars, and the model brief before drafting.
