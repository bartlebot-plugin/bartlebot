---
name: client-intake
description: Vet a prospective client — plaintiff side or defense side — through the firm's intake questionnaire and intake screen, adding the class-representative screen when the matter is a class, collective, or representative action. Produces an intake record in _intake/ and, on request, a recommendation memo. Use before engagement and before a case evaluation relies on the person.
argument-hint: '<prospect name, the matter and the other side, plaintiff or defense side, whether it is a class matter, the module (general-claim / defense-matter / pixel-healthcare / vppa), and where the answers come from — live interview, notes, a form in _inbox, or an email>'
---

# Client Intake Command

Run the **client-intake** skill for the prospect described below.

$ARGUMENTS

## Steps

1. Confirm the inputs — prospect, matter and other side, posture (plaintiff or defense side), class track (is the matter a class, collective, or representative action with this person as a named plaintiff?), matter module — and the source of answers. Default posture from `practice.posture` and the class track from `practice.class_actions` in `_system/firm-settings.md` only as the skill describes; otherwise ask. If no module fits, say so and run the core questionnaire alone.
2. Check `_intake/` for an existing folder for this person or organization. If one exists, update it rather than starting over, and say what changed.
3. Run the core questionnaire, the matter module, and on the class track the class-representative module, per the skill: one topic at a time in a live interview; otherwise read the notes, form, or email and map each answer to its question. Leave `{not asked}` and `{does not recall}` where the source is silent. Do not infer. Hand the conflicts names (core section B) to the attorney as soon as they are collected.
4. Stop and report at any threshold red flag; continue only on the attorney's instruction. A defense-side response deadline that is near or unknown is reported at once.
5. Run the intake screen (G1–G7) and, on the class track, the class-representative screen (C1–C4). Write the intake record to `_intake/<Last-First>_<YYYY-MM-DD>/intake-record.md`; place collected documents in `documents/` beside it.
6. Report: the screen tables, the red flags, and the documents outstanding. Offer the recommendation memo; draft it only if asked.

Do not create tasks or calendar entries from intake. If the attorney decides to engage, `/bartlebot:open-case` takes over and moves the intake folder into the case's `engagement/` folder.
