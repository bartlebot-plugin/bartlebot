---
name: client-intake
description: Vet a prospective client through the firm's intake questionnaire — conflicts information, facts, agreements, documents, devices and preservation, damages or exposure, prior claims and litigation, credibility, and communication preferences — for plaintiff-side or defense-side matters; screens for threshold problems; produces an intake record and, on request, a recommendation memo. In class, collective, or representative matters, adds the class-representative adequacy and typicality screen. MANDATORY TRIGGERS — client intake, intake questionnaire, vet a client, vet a plaintiff, vetting form, potential class representative, class rep screening, named plaintiff screening, intake interview, new client, prospective client, prospective plaintiff, prospective defendant client. Use whenever someone new is being considered as a client or as a named plaintiff, before engagement and before the case-evaluation memo relies on that person.
argument-hint: '<prospect name, the matter and the other side, plaintiff or defense side, whether it is a class matter, the module (general-claim / defense-matter / pixel-healthcare / vppa), and where the answers come from — live interview, notes, a form in _inbox, or an email>'
---

# Client Intake

## Running This Skill

Vet the prospect described in the user's request.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Steps

1. Confirm the inputs — prospect, matter and other side, posture (plaintiff or defense side), class track (is the matter a class, collective, or representative action with this person as a named plaintiff?), matter module — and the source of answers. Default posture from `practice.posture` and the class track from `practice.class_actions` in `_system/firm-settings.md` only as Inputs below describes; otherwise ask. If no module fits, say so and run the core questionnaire alone.
2. Check `_intake/` for an existing folder for this person or organization. If one exists, update it rather than starting over, and say what changed.
3. Run the core questionnaire, the matter module, and on the class track the class-representative module, as the sections below describe: one topic at a time in a live interview; otherwise read the notes, form, or email and map each answer to its question. Leave `{not asked}` and `{does not recall}` where the source is silent. Do not infer. Hand the conflicts names (core section B) to the attorney as soon as they are collected.
4. Stop and report at any threshold red flag; continue only on the attorney's instruction. A defense-side response deadline that is near or unknown is reported at once.
5. Run the intake screen (G1–G7) and, on the class track, the class-representative screen (C1–C4). Write the intake record to `_intake/<Last-First>_<YYYY-MM-DD>/intake-record.md`; place collected documents in `documents/` beside it.
6. Report: the screen tables, the red flags, and the documents outstanding. Offer the recommendation memo; draft it only if asked.

Do not create tasks or calendar entries from intake. If the attorney decides to engage, `/bartlebot:open-case` takes over and moves the intake folder into the case's `engagement/` folder.

---

A structured interview and screen for anyone the firm is considering as a client, on either side of a case, and for anyone being considered as a named plaintiff in a class, collective, or representative action. The skill produces one document, the intake record, and on request a one-page recommendation memo. It never decides engagement; the attorney does.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before writing to a case folder. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Intake records in `_intake/` are new files and are written as usual. Solo mode: no change.

## What the skill does

1. Runs (or completes from notes) the **core questionnaire**, the facts every intake needs, plus a **matter module** with the questions that establish the claim or defense and preserve the evidence for that kind of matter.
2. On the class track only, adds the **class-representative module**: the duties questions and the adequacy and typicality screen.
3. Applies the **intake screen** (G1–G7, every intake) and, on the class track, the **class-representative screen** (C1–C4), listing every red flag with the fact behind it.
4. Writes the **intake record** to `_intake/<Last-First>_<YYYY-MM-DD>/` (a prospect has no case folder yet; for an organization use its short name, e.g. `_intake/Acme-Corp_2026-11-06/`). When the matter is opened, `/bartlebot:open-case` moves the folder into the case's `engagement/` folder.
5. On request, drafts a **recommendation memo** (draft-memo skill): one page on the person, the screen results, and the documents still to be collected.

## Inputs

- The matter the person is being vetted for (name or short description) and the other side (defendant, plaintiff, or website at issue).
- **Posture**: is the prospect bringing a claim (plaintiff side) or facing one (defense side)? Take it from the request; if unclear, use `practice.posture` in `_system/firm-settings.md` as the default when it is `plaintiff` or `defense`, and ask when it is `both` or missing.
- **Class track**: is the matter pleaded or proposed as a class, collective, or representative action, and is the person being considered as a named plaintiff? If the request does not say, ask. If `practice.class_actions` is `false` and nothing suggests a class matter, assume it is not one and say so in the record.
- The **matter module** (from `references/modules/`):

  | Module | Use for |
  |---|---|
  | `general-claim` | Plaintiff-side individual claims: property loss, consumer, contract, employment, or any claim no other module covers. Also the default for a class matter with no case-type module. |
  | `defense-matter` | A prospect who has been sued, served, or threatened with a claim. |
  | `pixel-healthcare` | Privacy class actions: a hospital or provider website sharing patient activity with a third party. |
  | `vppa` | Privacy class actions: a video or subscription site sharing viewing data (Video Privacy Protection Act). |
  | `class-representative` | Added on the class track, with one of the modules above. Plaintiff side only. |

  If no module fits, run the core questionnaire alone and say which module the matter type would need.
- The source of answers: a live interview (the attorney or staff relays the person's answers), interview notes or a completed form in `_inbox/` or supplied in chat, or an email chain from the prospect.

Never contact the prospect directly, and never draw answers from anything but the sources above. An unanswered question stays `{not asked}`; a question the person could not answer is `{does not recall}`. Do not fill gaps by inference.

## Running the interview

Load `references/core-questionnaire.md`, the matter module, and on the class track `references/modules/class-representative.md`. Work through them in order (core, matter module, class-representative module), one topic at a time, in plain language. Record every answer verbatim or in a close paraphrase marked as such. Where a module says **Verify**, ask for the document and record whether it is in hand, promised, or unavailable.

Take the conflicts information (core section B) early, and give it to the attorney for the firm's conflicts check before the interview goes deep into the facts. The skill records names; it does not clear conflicts.

Stop the interview and report to the attorney when a **threshold red flag** appears (the core and module files mark them), for example: a conflict with the firm or an existing client surfaces; another firm already represents the person in the matter; a bankruptcy is pending or was filed while the claim existed; the person signed an arbitration agreement, class-action waiver, or release with the other side; the person's own timeline suggests a limitations problem; on the defense side, a response deadline is imminent; on the class track, the person is outside the proposed class. Continue only if the attorney says so.

## The intake screen (every intake)

Run after the questionnaire. Each item is answered Yes / No / Unknown with the supporting fact quoted from the record. It is a checklist for the attorney, not a legal conclusion.

| # | Screen item | Why it matters |
|---|---|---|
| G1 | Conflicts information complete (the person, related people or entities, the other side, other involved parties), and no relationship with the firm, its lawyers or staff, or the other side surfaced that the attorney must review | Conflicts check |
| G2 | No arbitration agreement, release, or settlement with the other side that may bar or redirect the claim, or the document is flagged for review (defense side: record any arbitration clause as a possible defense) | Threshold barrier |
| G3 | Timing: plaintiff side, the person's timeline raises no apparent limitations problem as the attorney has described the period; defense side, the date of service and the response deadline are identified | Deadlines |
| G4 | No bankruptcy pending or filed since the claim arose (plaintiff side: a claim may belong to the estate unless the trustee abandons it; defense side: an automatic stay may apply) | Standing, stay |
| G5 | Credibility facts recorded: convictions, prior testimony, prior litigation, public statements about the matter | Credibility |
| G6 | Preservation acknowledged: documents and every device used are kept, nothing deleted or disposed of (an organization: a litigation hold to the right custodians) | Evidence |
| G7 | Documents the module lists as **Verify** are in hand or promised | Proof |

## The class-representative screen (class track only)

Run with `references/modules/class-representative.md`. The screen tracks the adequacy and typicality requirements of Fed. R. Civ. P. 23(a)(3)–(4) and the state's class-action rule (for example, Cal. Code Civ. Proc. § 382); for a collective or representative action, the attorney says which standard governs. It is a checklist, not a legal conclusion.

| # | Screen item | Why it matters |
|---|---|---|
| C1 | Member of the proposed class on the module's membership facts | Standing and typicality |
| C2 | No class-action waiver, and no unique defense that would occupy the case (written consent, individual settlement, a limitations problem on the person's own timeline) | Typicality, threshold barrier |
| C3 | No relationship to the firm, its lawyers or staff, or another named plaintiff that a defendant could call a conflict, and no interest at odds with the class (prior class-representative service is recorded, not penalized) | Adequacy |
| C4 | Willing and able to serve: understands the duties (respond to discovery, sit for deposition, stay informed, put the class first in settlement), available, reachable | Adequacy |

## The intake record

Use `references/intake-record-template.md`. One Markdown file, `intake-record.md`, in the prospect's `_intake/` folder, with collected documents beside it in `documents/`. Mark the file `ATTORNEY WORK PRODUCT — PRIVILEGED` at the top.

The record holds personal information and, in some matters, medical, financial, or other sensitive information. It stays in `_intake/` (later the case's `engagement/` folder). Do not copy its contents into case-analysis files, memory, the case index, or any summary beyond what the screen needs. Record health details only to the extent the matter requires, and only what the person volunteers.

## Recommendation memo

Only when asked. Use the draft-memo skill (`Memorandum.dotx`), one page: who the person is and how they came to the firm; the claim or defense in two sentences (on the class track, the class-membership facts); screen results (list only the items answered No or Unknown, with the fact); documents outstanding; a recommendation limited to "proceed to engagement," "proceed once [document] is reviewed," or "do not proceed because [screen item]." No characterization of the person beyond the facts recorded.

## Integration

- **case-evaluation** relies on this record for its Client Evaluation section (and, on the class track, the class-representative analysis); run intake before or alongside evaluation.
- **open-case** moves `_intake/<prospect>/` into the case's `engagement/` folder and creates the preservation-letter task; the record's device list feeds the preservation letter.
- **fee-agreement** uses the record's name, residence, and class-track answer to choose and fill the agreement.
- **draft-memo** formats the recommendation memo.
- Firm-side forms the questionnaire was built from may be kept in `_system/intake-checklists/`; the plugin's `references/` files are the working versions.
