---
name: proof-outline
description: Build and maintain a proof outline for trial — for each claim and defense, the exact legal test for every element as it will be proposed in the jury charge, the key admissible evidence for it stated one fact per bullet with a cite, and the evidence still NEEDED with the discovery request, subpoena, or deposition that will get it. Works for the plaintiff or the defendant, in individual and class trials; class-wide proof uses only evidence common to the class. Also derives a deposition and written-discovery plan from the NEEDED entries. MANDATORY TRIGGERS — proof outline, order of proof, proof chart, elements and evidence, what do we need to prove, what evidence do we have for each element, evidence gaps, trial proof, discovery plan for trial, who do we need to depose, deposition candidates. Use when a case moves from pleadings or class certification to merits discovery, when a trial date is set, or whenever the user asks what is proved and what is missing.
argument-hint: '<case name; optionally the claims or subclasses to cover — e.g. "Smith v. Acme, fraud and contract claims" or "update the Roe proof outline with the Jones deposition">'
---

# Proof Outline Skill

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

A proof outline lists, for each element of each claim and defense, the legal test the factfinder will apply, the evidence that meets it, and the evidence still missing. The trial team uses it to decide what discovery to take, which witnesses to call, and what the jury charge must say. It serves either side: the party with the burden uses it to assemble its proof, and the party without the burden uses it to find where the other side's proof fails. It is short. A reader should be able to check any line of it against the record in a minute.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before updating case files. The outline, the discovery plan, and a draft charge are new work-product files and are written as usual. If the user is not the case's acting manager, queue each case-file update. Solo mode: no change.

## Before You Begin

1. Read `_system/protocols.md` and the case's `00-master-summary.md`.
2. Load `01-claims-and-elements.md`, `03-witness-summaries.md`, `04-legal-issues.md`, `05-discovery-status.md`, and `07-procedural-history.md`. Read the operative complaint and answer, any class certification order and trial plan, and any appellate opinion in the case. Check `jury-charge/` for a draft charge and `work-product/` for an earlier outline.
3. Ask the scope questions together, and wait for the answers:
   - **Side.** Whether the firm represents the plaintiff or the defendant (confirm what the master summary says), and whether there are counterclaims or cross-claims.
   - **Individual or class trial.** For a class trial: which classes or subclasses, as certified or proposed, and the class period for each.
   - **Claims.** Which claims, and which theory of each (for a statute with several prongs or clauses, which ones).
   - **What else to include.** Affirmative defenses (for the defendant: which of the pleaded defenses will be tried); remedies; in a class trial, counts and class membership.
   - **Jury or court.** Which claims are tried to the jury and which to the court.
   - **Format and place.** Markdown in `work-product/` unless the user says otherwise.
4. **If there is no draft jury charge, say so and offer to draft the instructions for the claims in scope next.** The outline and the charge are checked against each other (Step 6). An element in one that is missing from the other is an error in one of them.

## Step 1: State the Legal Test for Each Element

The test is the center of each entry. State it exactly as the firm will propose it in the jury charge.

- **Track the governing language.** Quote the statute's operative words, then any controlling decision that construes them, with a pinpoint cite. Where a pattern jury instruction covers the claim, follow it and cite it. Where none does, say so in the outline's last part.
- **One wording, used everywhere.** Use the same words for the same test in every part of the outline and in the charge. A test called "significant risk" in one place is never "substantial risk" in another.
- **Read the primary source before stating the test.** Use the text of the statute, the pattern instruction, and the decision. If the text is not in `legal-research/` or `_references/`, ask the user for it. Never state a test from memory.
- **Use the version in force.** Check whether the statute or its definitions were amended, or subsections relettered, during the relevant period (in a class case, the whole class period). Ask for the session laws when the history is unclear. If the element changed, either state each version with its dates or, with the user's approval, state the conditions common to every version. Use the current edition of the pattern instructions and name it.
- **Split by element, clause, and actor.** A statute that can be violated in several ways gets one element for each way the firm will argue. Where liability depends on a third party's conduct (aiding, agency, conspiracy), give the third party's conduct and the defendant's connection to it separate elements.
- **Say who has the burden** when it is not the usual one or is contested.
- **Do not decide open questions silently.** Do not write that one element depends on another, that a term has a narrow meaning, or that a test from one section governs another unless a cited authority says so. Where the text allows a reading that favors the client and no controlling authority forecloses it, state the test as the firm will argue it and list the question in the outline's last part with the authority each way. Name adverse authority there. If the user asks whether any authority supports a reading and none does, say none does.

## Step 2: Choose the Evidence

Use only the key evidence the firm will rely on at trial. Three to eight facts for an element is typical. Leave cumulative evidence out.

**Preference among sources:** the opposing party's admissions (verified discovery responses, corporate-designee and employee testimony, its expert's concessions), then the opposing party's own documents, then third-party testimony and documents, then our witnesses and experts.

**Class trial, for the party proving a claim class-wide.** Every fact must be common to the class and true for the whole class period.

- Leave out evidence that applies only to part of the period, to some class members, or to a practice that came and went. If such evidence matters, tell the user and ask before using it.
- Look for the **common baseline**: the conduct that occurred for every class member throughout the period. Build each element on proof that the baseline alone meets the test. An opposing expert's concession that the baseline always occurred is the best evidence of it.
- Include one or two examples from the class representatives for an element where they make the proof concrete. Begin each with *Example:*.
- State class-wide numbers (counts of transactions, members, events) with the source and the date range the source covers.

**Class trial, for the party opposing class-wide proof.** Use two kinds of evidence, and label which is which. First, evidence that defeats the element for the whole class. Second, evidence that the element cannot be proved with common evidence: the practice changed during the period, applied to some members only, or turns on each member's own knowledge, consent, or conduct. Begin each fact of the second kind with *Varies:*. Evidence about the class representatives goes in as *Example:*.

**Individual trial.** Use the evidence of what happened to this plaintiff. Pattern-and-practice evidence goes in only where an element calls for it (knowledge, intent, notice, punitive damages) or to corroborate. Add the proof of this plaintiff's damages (Step 4).

**The other side's proof.** For each element on which the other side has the burden, also identify the evidence the other side will rely on, from its pleadings, discovery responses, expert reports, and briefs. State it as neutrally as our own, with cites. Do not guess at evidence the other side has not disclosed; if its proof of an element is unknown, say so and consider a contention interrogatory under NEEDED.

**Evidence from other cases and public records.** Another party's statements in another case are not the opposing party's admissions. Use them only with a stated route to admission, usually an expert who may rely on them, and say in the cite where the material came from. If the route to admission is uncertain, list it in the outline's last part.

**Experts.** An opinion the firm expects but does not yet have in a report or testimony goes in as a fact bullet that begins "Expert opinion that …" with a placeholder cite: `({cite [expert's name]}.)`. Do not attribute to an expert an opinion the expert has disclaimed.

## Step 3: Write Each Element in This Format

```markdown
### 2. [Element, in the Words of the Test]

**Test.** [The exact test, quoting the statute and controlling authority.] ([Cite, with pinpoint.])

- [One fact.] ([Witness page:line.])
- [One fact, quoting the witness or document where the words matter: "quoted words."] ([Exhibit or Bates number.])
- *Example:* [One fact about a class representative or the plaintiff.] ([Cite.])
- Expert opinion that [opinion]. ({cite [expert]}.)

**NEEDED:**

- [The missing fact or record.] *Source:* [the discovery request, subpoena, or deposition that will get it].
```

**Elements on which the other side has the burden** use the same Test line and put the bullets under two labels, in this order:

```markdown
**Their evidence.**

- [One fact the other side will offer.] ([Cite.])

**Our evidence.**

- [One fact that contradicts or undercuts the element.] ([Cite.])
- *Varies:* [In a class trial, one fact showing the element differs among class members or over the period.] ([Cite.])
```

If the element will not be contested, write `**Not contested.**` under the Test with one line saying why, and stop.

Rules for the bullets:

- **One fact for each bullet, and a cite for each bullet.** Never join several facts from several sources in a paragraph or a table cell.
- **State the fact; do not characterize it.** No adjectives of weight, no argument, no comment on what the fact shows or how strong it is. If a judgment must be recorded, it goes in a separate note marked `[assessment]`, outside the fact bullets, and is removed from any copy that circulates.
- **Quote exactly** when the words are the evidence. Check every quotation against the transcript or document.
- **Cite precisely:** deposition page and line, exhibit number and paragraph, Bates number, discovery response by set and number. Cite a source read only through someone else's summary as "per [the summary]" until it is checked.
- **Headings name the element** in the words of the test. They do not argue.
- **Placeholders.** A fact not confirmed against the source is marked `{verify}`. A placeholder or a question is always better than an unsupported statement.

Rules for **NEEDED**:

- List only evidence that requires a **new discovery request, subpoena, or deposition**. Each entry names the suggested source: a request for production, interrogatory, or request for admission to a named party; a document subpoena; a named or designee deposition.
- A document already produced that someone has to pull from the review database is not NEEDED. Ask the user for it in the reply and cite it by Bates number in the outline.
- An expert opinion not yet given is not NEEDED. It is a fact bullet with a placeholder cite (Step 2).
- Prefer the cheapest vehicle that will produce admissible proof: a request for admission or interrogatory before a deposition; documents before a designee.
- When the user rules out a source (for example, a non-party that will not respond in time), do not list it again. Find the proof through the opposing party's records or an expert, and record the decision in the discovery plan.
- If nothing is needed, write `**NEEDED:** None.`

## Step 4: The Parts of the Outline

Letter the parts and number the elements, so a reference such as "A.7" is exact.

1. **One part for each claim**, whichever side has the burden on it, and in a class trial one part for each claim for each class or subclass (and each third party whose conduct is at issue, when the proof differs). The part heading names the statute or cause of action, the class, and the actor. A second part that repeats an element with the same proof may refer to the first.
2. **Claims tried to the court.** Say so in the heading. A claim that borrows another claim's violation (an "unlawful" unfair-competition claim, for example) gets a short part that points to the elements it borrows and lists only what it adds.
3. **Affirmative defenses.**
   - *For the plaintiff:* a two-column table: the defense as pleaded (with its number in the answer), and the facts and evidence that answer it, each with a cite. Refer to an element by part and number where the proof is the same. Give a defense its own part, element by element, when it is a real trial issue.
   - *For the defendant:* one part for each affirmative defense that will be tried, with a test and fact bullets for each element, exactly as for a claim, since the defendant has the burden. List the pleaded defenses that will not be tried in one line, so the choice is visible.
   - Counterclaims and cross-claims are claims. The party asserting one proves it under item 1.
4. **Remedies.**
   - *Class trial:* **Counts and Class Membership.** For each class, the unit of recovery (each violation, each transaction, each member), the statutory amount with its cite, the records that count the units and identify the members, and a NEEDED list. Name the class representative for each class.
   - *Individual trial:* **Damages and Other Relief.** Each category of damages or relief, its legal measure with a cite, and the evidence of amount, in the same fact-bullet format.
   - *For the defendant, in either kind of trial:* the same part, with the plaintiff's measure and evidence under **Their evidence** and the facts that limit or defeat recovery (mitigation, offsets, causation, statutory caps, errors in the count or the class list) under **Our evidence**.
5. **Open Legal Questions That Affect the Charge.** A numbered list, one sentence each, with the lead authority each way. Include every question flagged in Step 1. Do not research these unless the user asks; the user decides when.

Open the file with a short italic note: working version, date, the related files (draft charge, any long version, any circulated Word copy). Mark the file as attorney work product.

## Step 5: Length

The outline is a working tool for the trial team, and a long one will not be read. If a first draft runs long, cut it to the key evidence before presenting it. When the user wants the fuller collection of evidence kept, save it beside the outline as `YYYY-MM-DD_Proof-Outline-Detailed.md` and keep the short version as the outline.

## Step 6: Check the Work

Do this before presenting the outline, and again after each substantial revision.

1. **Every test against its source.** Reread the statute, instruction, or decision and compare the wording.
2. **Every fact against the record.** Open the transcript page, exhibit, or response for each cite and confirm the fact and any quotation. Check whether another witness or a later document contradicts it; if so, either drop the fact or tell the user about the contrary evidence in the reply. Use a separate agent for this pass on a long outline when the user allows it.
3. **Against the jury charge.** Each element in the charge has an entry in the outline, and each test in the outline matches the firm's proposed instruction word for word. Where the other side has proposed a different instruction, note the difference in the outline's last part. Report every mismatch and fix whichever document is wrong.
4. **Class trial:** each fact offered as class-wide proof is common to the class and covers the whole period; each *Varies:* fact is cited to evidence of the difference.
5. **Format:** one fact for each bullet, a cite for each bullet, no characterization, NEEDED limited to new discovery.

Report to the user, briefly: what could not be verified, what rests on a secondhand source, which documents the user should pull, and any assumption made. Then wait for the user's edits.

## Step 7: Save, Circulate, and Keep Current

- **Save** as `[Case]/work-product/YYYY-MM-DD_Proof-Outline.md`. Add a line to the case's update log.
- **The Markdown is the working version.** The outline changes throughout discovery and trial preparation, so the Markdown file is not archived when a Word copy is made. This is an exception to the usual rule that the Word file becomes the working copy.
- **Word copy for circulation.** On request, convert a copy with the convert-to-word skill on the firm's memorandum template, addressed as the user directs. Leave out the opening note and every `{verify}`, `[assessment]`, and other internal flag, rewording a flagged item as a plain statement of what is not yet known. The memorandum template numbers headings itself, so remove the typed letters and numbers from the headings in the copy being converted and check that cross-references still match. If the user edits the Word copy, carry those edits back into the Markdown and say what changed.
- **The user's edits control.** Before revising, reread the saved file; the user may have edited it. Never restore text the user removed.
- **Update** the outline when a deposition is taken, a production arrives, an expert report is served, or the court rules on a question in the last part. Move each satisfied NEEDED entry up into the fact bullets with its cite.

## Step 8: Discovery Plan from the Outline

When the user asks who to depose or what discovery to serve, build the plan from the outline's NEEDED entries and nothing else. Save it as `[Case]/work-product/YYYY-MM-DD_Deposition-Candidates.md`.

1. **Top priority.** Ask the user which witnesses are top priority, or propose them and wait. For each, one line saying who the witness is and whether already deposed, then a two-column table with these rows: **Proof-outline need** (the parts and elements, such as "A.7"); **What the witness knows** (facts with cites); **Topics**; **Documents** (by Bates or exhibit number); **Logistics** (party or non-party, subpoena, location, representation, expected objections). For an entity, add **Vehicle** (documents first, then a custodian or designee) and **Witness**.
2. **Second priority.** A table: witness, proof-outline need, notes. Include alternates to take only if a top-priority witness leaves a gap.
3. **Written discovery in place of depositions.** A table: the need, the outline element, the vehicle.
4. **Not on this list.** Candidates considered and left off because the outline does not mark them as needed, so the choice is visible.
5. **Open items.** Addresses, entity names, agents for service, and timing, with who will find each.

Record the user's decisions about sources at the top (for example, no discovery from a named non-party). Keep any longer list of every candidate as `…-Detailed.md`.
