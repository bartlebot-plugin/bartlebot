---
name: case-evaluation
description: Evaluate potential class action cases for litigation viability. Conducts a structured, interactive evaluation covering threshold contractual barriers, liability (factual and legal), class certification prospects, venue, damages, defendant solvency, named plaintiff adequacy, expert costs, evidence gaps, and competing litigation — then produces a comprehensive evaluation memo with a go/no-go recommendation. MANDATORY TRIGGERS — case evaluation, evaluate a case, evaluate this case, new case intake, should we take this case, case assessment, viability analysis, potential case, prospective case, is this case worth pursuing, case screening, pre-filing evaluation, intake evaluation. Use whenever the user is deciding whether to pursue a new matter or needs to formalize the analysis behind that decision.
---

# Class Action Case Evaluation Skill

Evaluate potential class action cases through structured information gathering, legal research, and systematic analysis. The goal is a comprehensive evaluation memo that supports a well-reasoned engagement decision.

## Why This Skill Exists

Case evaluation is the highest-leverage decision in litigation. A thorough evaluation prevents two costly mistakes: passing on a strong case, and investing in a weak one. This skill structures the evaluation so that every critical factor is examined before the go/no-go decision — and so that the analysis is preserved as a reference document for the life of the case.

The evaluation is deliberately interactive. The skill does not guess at facts or assume legal conclusions. It asks questions, requests documents, identifies legal research that needs to happen, and pauses for the user's input at each stage. The final memo is only as good as the information that feeds it.

## When to Use This Skill

- A potential client contacts the firm about a possible class action
- The user asks whether a case is worth pursuing
- The user wants to formalize an existing informal evaluation
- The user wants to update or revisit a prior evaluation based on new information

## Workflow Overview

The evaluation proceeds in three phases:

1. **Information Gathering** — Interactive Q&A with the user to collect facts, identify documents, and surface threshold issues
2. **Legal Research** — Web search for orientation, then Westlaw queries via the legal-research skill for governing statutes and key authorities
3. **Evaluation Memo** — Structured written analysis with a recommendation

Do not skip to the memo. The quality of the output depends on the thoroughness of Phases 1 and 2.

---

## Phase 1: Information Gathering

### Step 1: Load Existing Context

If a case folder already exists in the BartleBot folder:
1. Read `00-master-summary.md`
2. Read `01-claims-and-elements.md`
3. Read any existing work product in the `work-product/` folder
4. Read `04-legal-issues.md` if it exists
5. Identify what is already known and what gaps remain

If no case folder exists yet, proceed directly to the intake interview.

### Step 2: Intake Interview

Ask the user targeted questions to build a complete picture. Do not ask all questions at once — group them into logical rounds and wait for answers before proceeding. Adapt follow-up questions based on what the user tells you.

Read `references/question-bank.md` for the full question bank organized by evaluation category. The question bank is a resource, not a script — use judgment about which questions are relevant based on the type of case, and skip questions the user has already answered (including through documents or prior conversation).

**Round 1 — The basics:**
- What happened? (the core facts in the user's own words)
- Who is the potential client?
- Who are the potential defendants?
- What type of claim is this? (antitrust, consumer, employment, privacy, securities, etc.)
- Is there a contract between the potential client and the defendant? If so, does it contain an arbitration clause, class action waiver, or forum selection clause?

The arbitration/class-action-waiver question is threshold. If the answer is yes or unknown, flag it immediately and ask the user to obtain the contract before proceeding further. An enforceable arbitration clause with a class action waiver can be dispositive.

**Round 2 — Depth on facts and class theory:**
- How many people are affected? How do you know?
- What is the proposed class definition?
- How did the potential client learn about the issue? Is this person typical of the class?
- What documents does the potential client have?
- Are there other potential class representatives?

**Round 3 — Litigation landscape:**
- Has anyone else filed a similar case? (Check PACER, news, legal databases)
- Is there a government investigation or enforcement action?
- Are there related proceedings (bankruptcy, regulatory, criminal)?
- What is the statute of limitations, and when did the potential client's injury accrue?

**Round 4 — Practical considerations:**
- Who are the defendants and can they pay a judgment? (public company, insured, assets)
- What venue options exist? Which are favorable?
- What experts will be needed, and what will they cost?
- Does the firm have the subject-matter expertise, or is co-counsel needed?

After each round, summarize what you've learned and identify gaps. Ask the user for any documents they can provide — contracts, communications, public filings, complaints from related cases, news articles. Read and analyze each document as it is provided.

### Step 3: Request Documents

Based on the intake interview, prepare a specific document request list. Common items include:

- The contract between the potential client and defendant (for arbitration/waiver check)
- Communications between the potential client and defendant
- The potential client's records (employment records, account statements, purchase history — depends on case type)
- Public filings (SEC filings, regulatory filings, PACER docket for related cases)
- News articles or press releases about the defendant's conduct
- Government enforcement actions or investigation documents
- Complaints from any related litigation

Present the list and explain why each item matters. Wait for the user to provide what they can before moving to Phase 2.

---

## Phase 2: Legal Research

### Step 1: Identify Research Questions

Based on the facts gathered in Phase 1, identify the specific legal questions that will determine case viability. Frame each as a research question. Common categories:

- **Governing legal standard**: What statute or common-law doctrine applies? What are the elements? Is there a circuit split?
- **Threshold defenses**: Arbitration enforceability, preemption, standing, statute of limitations
- **Class certification**: What does the case law say about certifying this type of class in the target jurisdiction?
- **Damages methodology**: What damages models have courts accepted for this type of claim?

Present the research questions to the user for confirmation and prioritization. The user may add questions or redirect focus.

### Step 2: Preliminary Web Research

Use web search to orient yourself on the legal landscape before going to Westlaw. This is for background only — not for citation in the memo.

Search for:
- Recent news about the defendant's conduct or related litigation
- DOJ/FTC/CFPB enforcement actions or guidance
- Law firm blogs or legal publications discussing the relevant legal issues
- PACER results for related class actions

Summarize findings for the user. This often surfaces competing cases, government investigations, or recent legal developments that reshape the evaluation.

### Step 3: Westlaw Research via Legal-Research Skill

For each research question that requires authoritative case law or statutory analysis, invoke the **legal-research** skill. Follow its full protocol: formulate Westlaw queries, present them to the user, process downloaded cases, identify gaps, and iterate.

The evaluation memo cannot reach reliable conclusions on legal questions without actual case law. Do not substitute web search results or general knowledge for Westlaw research. If the user cannot run Westlaw queries immediately, flag the legal research as an open item and note in the memo that conclusions on those issues are preliminary.

Key research areas that almost always require Westlaw:
- The governing legal standard and its application to analogous facts
- Class certification precedent in the target jurisdiction for this type of claim
- Statute of limitations and tolling doctrines
- Enforceability of any arbitration clause or class action waiver (if present)
- Damages models courts have accepted or rejected for this claim type

---

## Phase 3: Evaluation Memo

When Phases 1 and 2 are sufficiently complete (the user and Claude agree there is enough information to write a meaningful evaluation), draft the memo.

Save the memo to `[Case-Folder]/work-product/YYYY-MM-DD_case-evaluation-memo.md`.

If no case folder exists yet, create one following the case-analysis skill protocol, then save the memo there.

### Memo Structure

Follow the template in `references/evaluation-template.md`. The template provides the section structure and guidance on what each section should contain.

The evaluation framework covers these sections in order:

1. **Question Presented** — One sentence framing the engagement decision
2. **Short Answer** — 2-4 sentences stating the recommendation and key reasons
3. **Factual Background** — Narrative of the core facts, sourced to documents
4. **Threshold Issues** — Arbitration clauses, class action waivers, forum selection clauses, standing, statute of limitations. Any of these can be dispositive. Analyze each that is potentially in play. If the contract has not been reviewed, say so and flag it as a condition to proceeding.
5. **Liability Analysis — Facts** — What facts support each element of the claim? What facts are missing? Map evidence to elements the way the claims-and-elements file does.
6. **Liability Analysis — Legal Standard** — What legal standard applies? Is there a threshold legal question (like per se vs. rule of reason) that determines how hard the case will be? What does the case law say? Cite actual authorities from the Westlaw research.
7. **Class Certification** — Analyze each Rule 23 requirement (or state-law equivalent): numerosity, commonality, typicality, adequacy, predominance, superiority. Identify the strongest and weakest elements.
8. **Adequacy and Typicality of Potential Client** — Dedicated analysis of whether the potential client can serve as class representative. Strengths, vulnerabilities, unique defenses. Recommend whether to seek additional class representatives.
9. **Venue Analysis** — Identify all available venues. Analyze favorability (judicial attitudes, local rules, transfer risk, jury pool). Recommend a filing venue with reasons.
10. **Damages Theory and Estimated Range** — What is the theory of damages? What methodology would an expert use? Can damages be calculated class-wide? Rough order-of-magnitude estimate if possible, with stated assumptions. If not possible to estimate yet, identify what information is needed.
11. **Defendant's Ability to Pay** — Public company financials, insurance coverage, asset base, bankruptcy risk. Is the defendant judgment-proof? Will the judgment be collectible?
12. **Expert Expenses** — What experts are needed (economist, industry expert, damages expert, liability expert)? Estimated cost and timing for each. When in the case lifecycle will each expert be needed? Total estimated expert budget through trial.
13. **Available Evidence and Discovery Gap Analysis** — What evidence exists now? What critical evidence requires discovery? What is the risk that discovery will not produce what is needed?
14. **Competing and Related Litigation** — Other filed cases, government investigations, regulatory proceedings. How do these affect timing, strategy, and the value of filing?
15. **Overall Risk Assessment and Recommendation** — Synthesize all factors into a clear recommendation: proceed, decline, or proceed with conditions. State the conditions explicitly. Identify the top 3 risks and the top 3 strengths. Outline next steps if proceeding.

### Writing Standards

Follow the voice, tone, and credibility standards in `CLAUDE.md`:
- Authoritative but not overstated. Let facts and law speak for themselves.
- Every factual assertion sourced to a document. Every legal proposition cited to authority.
- Use `{verify}` placeholders for facts that cannot be confirmed from available sources.
- Use `{cite}` or `{find authority}` placeholders for legal propositions not yet supported by Westlaw research. Do not invent citations.
- Flag gaps explicitly rather than papering over them. A gap identified is more useful than a gap hidden.

### After the Memo

Once the memo is complete:
1. If a case folder was created, populate the standard case analysis files (master summary, claims and elements, etc.) using the case-analysis skill.
2. Create a `06-deadlines-and-tasks.md` entry for the engagement decision deadline if one exists.
3. Identify and present to the user any follow-up actions needed before the engagement decision (additional documents to obtain, legal research to complete, experts to consult).

---

## Integration with Other Skills

- **case-analysis**: After a positive evaluation, use this skill to set up the full case folder and populate case files from the evaluation work product.
- **legal-research**: Invoked during Phase 2 for all Westlaw-based research. The case-evaluation skill identifies the research questions; legal-research handles query construction, case processing, and gap analysis.
- **opinion-summary**: Used within legal-research to summarize individual authorities identified during the evaluation.
- **process-inbox**: If the user drops evaluation documents into the inbox, process them as part of the intake.
