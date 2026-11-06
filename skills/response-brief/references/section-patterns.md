# Response Brief — Section Patterns

Per-section drafting patterns for the response-brief skill. Loaded one pattern at a time in draft-brief Step 7; pasted into the Conventions Critic prompt for that section. Strategy, document structure, and quality control stay in `SKILL.md`.

## Response Strategy Patterns

### For Each Opponent Argument:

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

### Addressing Opponent Arguments Without Restating Them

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

### Authority Distinction Techniques

**Critical principle: Distinguish on material difference, not by satisfying the adverse test.** When distinguishing an unfavorable case, identify the single fact that makes the other case most materially different from ours. Frame the adverse case narrowly --- what it was actually about --- and explain why it does not reach our facts. Do NOT argue that our case's facts would satisfy the adverse case's legal test. Engaging with the adverse test on its own terms implicitly adopts that framework, which can create an unnecessarily high factual bar at the merits stage.

- **RIGHT**: "*Eisenhower* addressed the narrow question of whether a patient roster --- a simple list of names --- constitutes protected 'medical information.' The Court of Appeals in no way exempted substantive information about medical condition searches from CMIA protection."
- **WRONG**: "Unlike in *Eisenhower*, the information here satisfies the CMIA's definition of 'medical information' because it relates to patients' physical conditions and treatment." (This implicitly adopts *Eisenhower*'s framework and may set a higher bar than the law requires.)

**Distinction methods:**
- **Factual Distinction**: "Unlike in *Case*, where [key material difference], here [different facts]"
- **Narrow Framing**: "*Case* addressed the narrow question of [narrow issue]." --- confine the adverse holding to its facts
- **Procedural Distinction**: "The court in *Case* addressed [different procedural posture]"
- **Jurisdictional Distinction**: "The *Case* court applied [different state law/standard]"
- **Temporal Distinction**: "*Case* predates [subsequent legal development]"

### Triaging Opponent's Authorities

Not every case the opponent cites deserves a detailed response. Triage authorities into three tiers:

1. **Tier 1 --- Full Treatment (2--3 cases max)**: The opponent's strongest, most on-point authorities. Distinguish these in detail with specific factual or procedural differences. These are the cases that could actually matter to the Court.

2. **Tier 2 --- Brief Grouped Dismissal**: Weaker authorities that share a common deficiency. Handle in a single sentence or short paragraph: "[Party's] remaining citations are equally unavailing." Or: "[Party's] remaining authorities---*Case A*, *Case B*, and *Case C*---each involved [shared deficiency that distinguishes them]."

3. **Tier 3 --- Wholesale Dismissal**: Unpublished orders, out-of-jurisdiction trial court rulings, or clearly inapposite authorities. Dismiss in a sentence, citing the forum's citation rule: "The [Case A] and [Case B] orders are unpublished and not citable. ({forum's rule, e.g., Cal. Rules of Court, rule 8.1115(a)})" Or note their threshold deficiency and move on without individual analysis.

**Default error to avoid**: Giving every case equal treatment. This wastes pages and implies that weak authorities are worth engaging with seriously. When the opponent cites eight cases, identify the two that matter and dispatch the rest efficiently.

## Footnote Usage (Argument and Authorities)

Use footnotes for procedural or evidentiary points that would interrupt the argument's flow but need to be preserved for the record:

- Objections to the opponent's reliance on evidence outside the four corners of the pleading (e.g., citing website content without proper judicial notice, referring to documents not attached as exhibits)
- Procedural deficiencies in the opponent's filings (e.g., failure to supply copies of cited documents, failure to request judicial notice)
- Technical legal points that support the argument but would break the narrative if included in the text

Keep footnotes short. If the point is important enough to be part of the argument, put it in the text. If it is a procedural objection that the Court should note without disrupting the flow, put it in a footnote.
