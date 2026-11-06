---
name: opinion-summary
description: Create comprehensive case summaries of judicial opinions. MANDATORY TRIGGERS — summarize case, summarize cases, case summary, case summaries, case digest, review cases, analyze cases, read cases, brief a case, case law research, summarize authorities, summarize opinions, key cases, missing cases. Use for any task involving reading judicial opinions and producing structured summaries — whether for brief writing, hearing preparation, oral argument, general research, or filing into the case management system. Also triggers when the user provides case PDFs (in the inbox or otherwise) and asks to summarize, review, file, or analyze them.
---

# Case Summary Skill

Create structured case summaries that show how each authority is used in the litigation, enabling counsel to quickly understand each case's role and respond to opponent's arguments or judicial questions.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before updating `04-legal-issues.md` or other case files. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Opinions and summaries filed into `legal-research/` are new files and are written as usual; an opinion that would replace an existing file is queued. Solo mode: no change.

## Purpose

The goal is not merely to summarize holdings but to show:

1. How each party uses the case in their briefing
2. What the case actually holds (verified against the source)
3. Why the case matters to the specific legal issues at stake

## Requesting Cases for Westlaw Retrieval

When you need copies of cases that are not already in the case files, format your request for maximum retrieval speed:

**Format each citation as volume number, reporter abbreviation, and starting page number only.**

Examples:
- `123 F.Supp.2d 345`
- `456 F.3d 789`
- `78 Cal.App.4th 901`

**When requesting multiple cases, present a single semicolon-separated string:**

```
123 F.Supp.2d 345; 456 F.3d 789; 78 Cal.App.4th 901
```

**Do not include** party names, years, court identifiers, parentheticals, pinpoint cites, or any other information in this retrieval string. Volume, reporter, starting page only. The user will copy and paste this string directly into Westlaw's search.

## Output Format

Use this exact structure with H2 headings followed by colons. All content under headings must be block quotes (lines starting with `>`).

```markdown
# *Case Name* (Court Year) Citation

## Cited by:

> **[Party]'s [Brief Type] at [page]:** [How party uses case]
>
> **[Party]'s [Brief Type] at [page]:** [How opposing party uses case]

## Facts:

> [2-4 sentence summary of key facts]

## Holding:

> [1-2 key holdings only---be concise]

## Relevance:

> [1-3 key takeaways explaining why this case matters to the appeal]
```

## Detailed Instructions

### Section 1: Cited by

**Purpose:** Show how each party actually uses the case in their briefs.

**Requirements:**
- Cite to the page in the brief text where the case is substantively discussed, NOT the Table of Authorities
- Order citations chronologically in docket order: E.g., (1) Appellant/Plaintiff's Opening Brief, (2) Respondent/Defendant's Brief, (3) Reply Brief
- Omit any brief that does not cite the case substantively
- Do not note indirect citations or passing references
- Accurately characterize each party's use of the case

**Example:**
```markdown
## Cited by:

> **Plaintiffs' Opening Brief at 30:** Cited for the holding that "the focus on predominance should be on 'whether the elements necessary to establish liability are susceptible to common proof.'"
>
> **Defendant's Response Brief at 73:** Cited for the proposition that where the trial court's reasons "are unsound," "the preferred course is to remand."
```

### Section 2: Facts

**Purpose:** Provide context for understanding the holding.

**Requirements:**
- 2-4 sentences maximum
- Include only facts essential to understanding the legal issue
- Focus on facts analogous or distinguishable from the current case

### Section 3: Holding

**Purpose:** State what the court actually decided.

**Requirements:**
- 1-2 key holdings only
- Be concise---no extended discussion
- Verify language against the actual case, not brief characterizations
- Use precise legal terminology

### Section 4: Relevance

**Purpose:** Explain why this case matters to the current appeal.

**Requirements:**
- 1-3 key takeaways only
- Focus on how the case supports or undermines positions in the current litigation
- Do NOT include:
  - Anticipated responses to opposing arguments
  - Extended key quotes (save those for the brief itself)
  - Speculation about how judges might view the case
- Be direct about whether the case helps or hurts your client's position

## Research Process

1. **Search the case working directory** for copies of the case
2. **If copies are not available**, request them using the Westlaw retrieval format above
3. **Verify the actual case** against source documents---do not rely solely on how briefs characterize it
4. **Search each brief** to find where and how the case is cited
5. **Cross-reference** brief characterizations against actual case language
6. **Note discrepancies** if a party mischaracterizes a holding

## Quality Standards

- **Accuracy:** Every statement must be verifiable against source documents
- **Concision:** Respect the reader's time; eliminate unnecessary words
- **Utility:** Focus on information useful for brief writing or argument preparation
- **Honesty:** Acknowledge adverse authority; do not spin unfavorable holdings

## Common Errors to Avoid

1. Citing to Table of Authorities page numbers instead of text pages
2. Including briefs that don't actually cite the case
3. Over-lengthy Holdings or Relevance sections
4. Copying party characterizations without verifying against actual case
5. Including speculative "responses to anticipated arguments"

## Link to the Opinion (protocols §20)

Near the top of every summary, below the citation, add a **File:** line linking the opinion PDF with a relative Markdown link, path relative to the summary and spaces as `%20` — for a summary in `legal-research/case-summaries/` and the opinion in `legal-research/class-certification/`: `**File:** [Smith v Facebook Inc (ND Cal).pdf](../class-certification/Smith%20v%20Facebook%20Inc%20(ND%20Cal).pdf)`. Link the highlighted copy the same way once it exists. If the opinion is filed in several issue folders, link the copy nearest the summary. Westlaw originals kept in a `_westlaw-originals/` subfolder are linked there. Then run the case's link check.

Every summary carries this line (11/4/2026). For summaries that lack it, `scripts/link_summary_pdfs.py` (runtime copy `_system/scripts/link_summary_pdfs.py`) inserts it: it matches the italic case name in the title to the PDF's file name (ignoring punctuation, Westlaw download numbers, and "(1)" re-download markers; a court or year parenthetical in the file name must agree with the title's citation), falls back to the summary's file name, links the highlighted copy too, and reports anything unmatched or ambiguous instead of guessing:

```
python3 -I -B "<BartleBot folder>/_system/scripts/link_summary_pdfs.py" "<BartleBot folder>" --case <Case-Folder> --apply
```

## PDF Highlighting

After creating the case summary, create a highlighted copy of the case PDF. The highlighted PDF enables the arguing attorney to quickly locate key passages during hearings and oral argument.

### When to Highlight

- Always create a highlighted PDF when summarizing a case, unless the user specifically declines.
- If a highlighted PDF already exists (`[CaseName]_Highlighted.pdf`), skip highlighting unless the user requests an update.

### What to Highlight

Apply highlights in five categories, using distinct colors for each:

| Category | Color | What to Highlight |
|----------|-------|-------------------|
| **Passages cited by both sides** | **Yellow** | The specific language from the opinion that either party quotes or closely paraphrases in their briefing. Search the briefs to identify exactly which sentences or phrases are cited. |
| **Procedural posture** | **Green** | The key language establishing how the case reached the deciding court — e.g., appeal from summary judgment, review of an order granting a motion to dismiss (or sustaining a demurrer), interlocutory appeal of a class certification order. Include the standard of review if stated. |
| **Key comparable/distinguishable facts** | **Blue** | Facts that make this case factually similar to or different from the current case. Focus on the facts the parties will argue about by analogy or distinction. |
| **Holdings** | **Orange** | The court's statements of its legal holdings — the rules of law the case establishes or applies. Focus on the operative holding language, not dicta. |
| **Rulings on relevant issues** | **Pink** | The court's actual ruling and disposition on the issues relevant to the current litigation — e.g., "affirmed the order granting class certification," "reversed the dismissal of the medical-privacy claim." |

### Highlighting Process

1. **Read the opinion** and identify passages falling into each category.
2. **Cross-reference the briefs** to confirm which passages are actually cited by the parties (for the yellow highlights).
3. **Cross-reference the case's `00-master-summary.md`** to identify which facts are comparable or distinguishable (for the blue highlights).
4. **Use PyMuPDF (fitz)** to apply highlights programmatically. Use `page.search_for()` to locate text, then `page.add_highlight_annot()` to apply the colored highlight.

### Technical Implementation

```python
import fitz  # PyMuPDF

# Color definitions (RGB, 0-1 scale)
COLORS = {
    "cited_passages": (1, 1, 0),        # Yellow
    "procedural_posture": (0.6, 1, 0.6), # Green
    "key_facts": (0.6, 0.8, 1),          # Blue
    "holdings": (1, 0.8, 0.4),           # Orange
    "rulings": (1, 0.75, 0.8),           # Pink
}

def highlight_text(doc, search_text, color):
    """Search for text across all pages and apply highlight annotation."""
    for page in doc:
        text_instances = page.search_for(search_text)
        if text_instances:
            annot = page.add_highlight_annot(text_instances)
            annot.set_colors(stroke=color)
            annot.update()

# Open the case PDF
doc = fitz.open("case.pdf")

# Apply highlights for each category
for passage in cited_passages:
    highlight_text(doc, passage, COLORS["cited_passages"])

for passage in procedural_posture_passages:
    highlight_text(doc, passage, COLORS["procedural_posture"])

# ... repeat for each category

doc.save("CaseName_Highlighted.pdf")
doc.close()
```

### Handling Long Passages

When a passage to highlight spans multiple lines or paragraphs:
- Break it into shorter search strings (1-2 sentences each) that `search_for()` can reliably match.
- The search text must match the PDF's actual text exactly, including spacing and punctuation. Use `page.get_text()` to verify exact text content if a search fails.

### Handling Search Failures

If `search_for()` returns no results for a passage you know is in the opinion:
- The PDF may use different whitespace, ligatures, or character encoding.
- Try shorter, more distinctive fragments of the passage.
- Use `page.get_text()` to extract the raw text and compare character-by-character if needed.

### Quality Standards

- **Precision:** Highlight only the specific relevant language, not entire paragraphs. Aim for the tightest possible selection.
- **Completeness:** Every passage cited in the briefs should have a yellow highlight. Every holding relevant to the current case should have an orange highlight.
- **Accuracy:** Verify that highlights land on the correct text. Open and review the highlighted PDF before saving.
- **Restraint:** Do not over-highlight. If more than roughly 20% of the opinion is highlighted, reassess whether every highlight is necessary.

### File Naming Convention for Highlighted PDFs

Use format: `[CaseName]_Highlighted.pdf`

Save in the same directory as the source PDF.

Examples:
- `Brinker_Highlighted.pdf`
- `In_re_Meta_Pixel_Highlighted.pdf`

---

## File Naming Convention

Use format: `[CaseName]_Case_Summary.md`

Examples:
- `Brinker_Case_Summary.md`
- `In_re_Meta_Pixel_Case_Summary.md`
- `Daar_Case_Summary.md`
