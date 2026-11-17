---
name: reply-brief
description: Draft effective legal reply briefs that maintain offensive positioning while strategically addressing opposition arguments. Use for replies in support of motions, final response documents, or any follow-up legal argument requiring strategic response to opposition arguments while maintaining offensive positioning and fighting on favorable ground.
---

# Reply Brief Writing Skill

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

## Overview
This skill enables drafting of effective legal reply briefs that maintain offensive positioning while strategically addressing opposition arguments. Reply briefs are final-word documents that must reinforce original arguments while exposing weaknesses in opponent responses.

## How This Skill Is Used

Briefs are drafted under the draft-brief protocol: local-rule check, outline, counsel's approval, then section-by-section drafting with critic review. This file supplies the rules for one brief type within that protocol. If this skill was triggered directly by a request to draft a brief, load `bartlebot:draft-brief` first and follow it. Do not draft a brief from this file alone.

## Document Loading

Before drafting, load and review all relevant case documents from the working directory:
1. **Your original motion or brief** — The motion you filed that prompted the opposition
2. **The opponent's opposition** — The brief you are replying to. Read it completely.
3. Case analysis files (master summary, claims and elements, chronology, legal issues)
4. Existing case summaries of key authorities
5. The shared references in the plugin-root `references/brief-writing/` directory (conventions, exemplars, citation formats) and this skill's model brief

## Shared Drafting Standards

Voice, introductions, statement of facts, headings, use of authorities, sentence-level style, citation form, quotation rules, banned phrases, transitions, Markdown markup, and the Westlaw retrieval format all live in the plugin-root `references/brief-writing/brief-writing-conventions.md`, which controls where this file differs. Read it, `gold-standard-exemplars.md`, and `brief-review-checklist.md` before drafting. From this skill's base directory, that folder is `../../references/brief-writing/`; read each file in full.

## Core Strategic Principles

### 1. Fight on Your Own Ground - Do Not Repeat Opposition Arguments
- **Avoid restating opponent's arguments**: Never say "{Opponent} argues that..."
  - Instead of: "Defendants argue X, but they are wrong because..."
  - Use: "The Court should reject Defendants' unsupported contention that..."
- **Reframe negatively**: "The Court should reject {opponent's} argument that..."
- **Or show failure**: "{Opponent} also fails to cite any caselaw supporting its contention that..."
- **Emphasize why they're wrong in same sentence** when referring to their arguments
- **Keep our vocabulary**: use the defined terms of our opening brief; do not pick up the coinages, labels, or characterizations the opposition uses. Where one must be mentioned, quote and attribute it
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

## Section Patterns

Per-section drafting patterns for this brief type. When drafting a section (draft-brief Step 7), apply the pattern for that section type and paste that pattern into the Conventions Critic's prompt; the critic does not read this file or the full conventions.

### Reply Strategy Framework

#### Response Techniques

##### 1. Concession Exploitation
- **Identify Admissions**: "{Opponent} concedes that [key fact]"
- **Draw Implications**: "This concession establishes [legal conclusion]"
- **Connect to Standards**: "Under [legal test], this concession requires [result]"

##### 2. Addressing Opponent's Mischaracterizations
- **Direct correction**: "In fact, however, [correct version]"
- **Show the error**: "[Opponent] speculates incorrectly that..."
- **Professional tone**: Use "misstate" NOT "misrepresent"

##### 3. Burden Reminder and Standards Control
- **Refocus Standards**: "{Opponent} still has not shown..."
- **Highlight Gaps**: "The opposition fails to address..."
- **Show continuing failure**: Demonstrate they still haven't met their burden after opposition

##### 4. Authority and Evidence Challenge
- **Show lack of supporting authority**: "{Opponent} fails to cite any caselaw supporting..."
- **Distinguish their cited cases**: Use factual differences, procedural posture, jurisdictional differences
- **Check their characterizations**: Compare what they say about cases to actual holdings

#### Re-analogizing and Intercepting (see conventions, Using Authorities)
- **Rebound**: when the opposition distinguishes our authority, show the outcome did not hinge on the claimed distinction, or that the distinction cuts our way.
- **Interception**: when the opposition's own case contains language or a holding that supports us, quote it affirmatively before distinguishing anything.

#### Focus on Lack of Authority for Other Side's Position
1. Show they haven't cited on-point cases
2. Distinguish contrary authority (use "misstate" NOT "misrepresent")
3. Check for mischaracterization against actual holdings
4. Don't attack other courts' reasoning unless absolutely necessary
5. **Distinguishing unfavorable cases**: Lead with the single most material factual difference. The goal is to show the case is inapposite — not to win under its framework. Do NOT argue that our facts satisfy the adverse case's legal test; doing so implicitly adopts that framework and can set an unnecessarily high factual bar at the merits stage.
   - Formula: Acknowledge → Identify key factual differences → Explain why it doesn't apply
   - **RIGHT**: "*Eisenhower* addressed the narrow question of whether a patient roster — a simple list of names — constitutes protected 'medical information.'" (Points to material difference, frames narrowly.)
   - **WRONG**: "Plaintiffs here allege facts that satisfy the *Eisenhower* standard because..." (Adopts adverse framework, concedes their test governs.)

### Advanced Reply Techniques

##### The "Fighting on Your Own Ground" Principle
- **Return to Framework**: "The real issue remains [original framing]"
- **Emphasize Standards**: "The applicable test requires [your interpretation]"
- **Highlight Record**: "The undisputed evidence shows [favorable facts]"

##### Common Opposition Failures to Exploit
1. **Failure to Address Elements**: "{Opponent's} opposition does not even mention [required element]"
2. **Inconsistent Positions**: "This argument contradicts {opponent's} earlier contention that..."
3. **Misapplied Authority**: "The case {opponent} relies on actually supports Plaintiffs' position because..."
4. **Factual Misstatements**: "Contrary to {opponent's} assertion, the record shows..."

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
- **`gold-standard-exemplars.md`** — passages from government briefs that exemplify the conventions
- **`brief-review-checklist.md`** — the section-by-section review questions the critics and the QC pass apply
- **`basic_citation_formats.pdf`** — Bluebook and California Style Manual comparison chart (for California state-court filings; other states' manuals are not covered)

This skill's own `references/` directory holds the **model brief** (`reply_example.md`) demonstrating "fight on your own ground" technique.

Read the conventions and the exemplars before drafting. Read the model brief only when the firm has no `_system/brief-style-exemplars.md` or counsel asks for it.
