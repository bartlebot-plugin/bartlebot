---
name: client-intake
description: Vet a prospective client or class representative through the firm's intake questionnaire and adequacy screen, producing an intake record in _intake/ and, on request, a recommendation memo. Use before engagement and before a case evaluation relies on the person.
argument-hint: '<prospect name, the matter or defendant, the case type (pixel-healthcare / vppa / general-claim), and where the answers come from — live interview, notes, a form in _inbox, or an email>'
---

# Client Intake Command

Run the **client-intake** skill for the prospect described below.

$ARGUMENTS

## Steps

1. Confirm the three inputs — prospect, matter, case type — and the source of answers. If the case type is unclear, ask; if no module fits, say so and run the core questionnaire alone.
2. Check `Claude Cases/_intake/` for an existing folder for this person. If one exists, update it rather than starting over, and say what changed.
3. Run the core questionnaire and the module per the skill: one topic at a time in a live interview; otherwise read the notes, form, or email and map each answer to its question. Leave `{not asked}` and `{does not recall}` where the source is silent. Do not infer.
4. Stop and report at any threshold red flag; continue only on the attorney's instruction.
5. Run the screen (S1–S9) and write the intake record to `_intake/<Last-First>_<YYYY-MM-DD>/intake-record.md`; place collected documents in `documents/` beside it.
6. Report: the screen table, the red flags, and the documents outstanding. Offer the recommendation memo; draft it only if asked.

Do not create Todoist tasks or calendar entries from intake. If the attorney decides to engage, `/bartlebot:open-case` takes over.
