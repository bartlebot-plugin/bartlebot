---
name: draft-deposition-outline
description: Generate a draft deposition outline for the specified deponent. Reviews the case file, suggests relevant examination topics based on the deponent's role, and pauses for the user to add or modify topics before drafting the full outline. Use when preparing for any witness deposition.
argument-hint: '<deponent name and role, e.g. "John Smith, Acme IT Director" or "PMK of Vendor Co. re tracking technologies">'
---

# Draft Deposition Outline Command

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

Generate a comprehensive deposition outline for the specified deponent.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Step 1: Gather Case Context

Review the case working directory for:
1. Case analysis files (master summary, claims and elements, chronology)
2. Relevant pleadings (complaint, answer, discovery requests and responses)
3. Prior deposition transcripts
4. Document productions (especially documents produced by or relevant to the deponent)
5. Subpoena and document requests directed to the deponent
6. Consultant or expert reports relevant to this witness

## Step 2: Identify the Deponent's Role

Based on the user's description and the case file, determine:
- Who this person is and their relationship to the case
- Whether this is a party witness, corporate representative (PMK/30(b)(6)), or third party
- What topics this witness is likely to have knowledge about
- What documents are associated with this witness

## Step 3: Suggest Examination Topics

**PAUSE HERE.** Based on the case file review, present the user with a suggested list of examination topics for this deponent. Organize topics by category:

### Suggested Topics for [Deponent Name]:

**Background and Foundation**
- [topic 1]
- [topic 2]

**[Category based on case — e.g., "Tracking Technology Implementation"]**
- [topic 3]
- [topic 4]

**[Category — e.g., "Data Collection and Sharing"]**
- [topic 5]
- [topic 6]

**[Category — e.g., "Policies and Procedures"]**
- [topic 7]

**Document Production**
- [status of production, outstanding requests]

For each suggested topic, include a brief note explaining why it's relevant (e.g., "relevant to the disclosure-without-authorization element of the privacy claim" or, in a class action, "needed for class certification — uniformity of practices").

**Ask the user:**
> "Here are my suggested examination topics for [deponent]. Please review and let me know:
> 1. Any topics to add
> 2. Any topics to remove or deprioritize
> 3. Any specific facts, documents, or admissions you want to focus on
> 4. Any strategic considerations (information to withhold for impeachment, related cases to develop facts for)"

**Wait for the user's response before proceeding to draft.**

## Step 4: Draft the Outline

After receiving the user's topic guidance, load and follow the **deposition-outline** skill to create the examination outline.

Ensure the outline:
- Starts broad before narrowing to specifics
- Does not reveal investigation details prematurely
- Includes exhibit placeholders with Bates numbers where available
- Contains internal attorney notes in italicized brackets
- Concludes with a numbered list of potential exhibits
- Covers all user-approved topics thoroughly

## Step 5: Save and Deliver

Draft in Markdown, convert to Word per the deposition-outline skill's Output Format, and archive the .md (convert-to-word Step 5). Save in the case working directory:
- Filename: `YYYY-MM-DD_Depo_Outline_[DeponentName].docx`

Present the user with a summary of:
- Topics covered in the outline
- Key documents referenced
- Any outstanding document requests that should be addressed before the deposition
- Suggested exhibits to prepare

## Deposition notices (on request)

If the user also wants the notice, build it from the firm's templates (`_system/templates/` first, plugin `references/templates/` second): `Depo Notice.dotx` (Rule 30 individual, with a subpoena duces tecum section — `{BODY}` is the documents list) or `30(b)(6) Notice.dotx` (`{BODY}` is the topics list), using the `- CAND` / `- CACD` variant in California federal courts (`- CAND` for N.D., E.D., or S.D. Cal.; `- CACD` for C.D. Cal.). These are federal-rule notices. In California state court use `CA Depo Notice.dotx`: `{BODY}` is the documents list; delete the Documents to Be Produced section when no documents are requested; keep only the Deponent paragraph that fits (a party's officer, managing agent, or employee, or a non-party served by subpoena); and fill `{Deponent}`, `{Day and Date}`, `{Time}`, `{Location and Address}`, and the court-reporting firm. If the deponent has already been deposed in the case, ask the user what stipulation or order allows a further deposition and state it in the Deponent section. In any other state court, look first for a deposition notice the firm has served in that court and copy its format onto the case's pleading shell; adapt the shell to the forum's deposition-notice rule only when there is none. Never copy a shell's run formatting onto new paragraphs (a shell's opening words are often set in capitals); give each new paragraph its style and nothing else. Convert with the convert-to-word skill: the markdown holds only the list; pass `--case-no`, `--title`, and `--fill` for `{Name}`, `{Names and Address}`, the date/time/place placeholders, `{Signing Date}`, and `{Service Date}`; resolve every placeholder the script reports open. Confirm the date, time, location, and court-reporter/videographer details with the user before delivering — never invent them.
