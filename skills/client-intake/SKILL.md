---
name: client-intake
description: Vet a prospective client or class representative through the firm's intake questionnaire; screens adequacy, typicality, and conflicts; produces an intake record and a recommendation memo. MANDATORY TRIGGERS — client intake, intake questionnaire, vet a client, vet a plaintiff, vetting form, potential class representative, class rep screening, named plaintiff screening, intake interview, new client, prospective client, prospective plaintiff. Use whenever someone new is being considered as a client or as a named plaintiff, before engagement and before the case-evaluation memo relies on that person.
---

# Client Intake and Class Representative Vetting

A structured interview and screen for anyone the firm is considering as a client or as a named plaintiff in a class action. The skill produces one document — the intake record — and, on request, a one-page recommendation memo. It never decides engagement; the attorney does.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before writing to a case folder. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. Intake records in `_intake/` are new files and are written as usual. Solo mode: no change.

## What the skill does

1. Runs (or completes from notes) the **core questionnaire** — contact and background facts every intake needs — plus one **case-type module** with the questions that establish class membership and preserve the evidence for that kind of case.
2. Applies the **adequacy and typicality screen** to the answers and lists every red flag with the fact behind it.
3. Writes the **intake record** to `Claude Cases/_intake/<Last-First>_<YYYY-MM-DD>/` (a prospect has no case folder yet). When the matter is opened, `/bartlebot:open-case` moves the folder into the case's `_control/`.
4. On request, drafts a **recommendation memo** (draft-memo skill) — one paragraph on the person, the screen results, and what documents remain to be collected.

## Inputs

- The case or matter the person is being vetted for (name or short description), and the defendant or website at issue.
- The case type, which selects the module: `pixel-healthcare` (hospital or provider website tracking), `vppa` (video or subscription site sharing viewing data), or `general-claim` (property loss, consumer, employment, or any other individual claim). If none fits, run the core questionnaire alone and say which module the case type would need.
- One of: a live interview (the attorney or staff relays the person's answers), interview notes or a completed form in `_inbox/` or supplied in chat, or an email chain from the prospect.

Never contact the prospect directly, and never draw answers from anything but the sources above. An unanswered question stays `{not asked}`; a question the person could not answer is `{does not recall}`. Do not fill gaps by inference.

## Running the interview

Load `references/core-questionnaire.md` and the module file from `references/modules/`. Work through them in order, one topic at a time, in plain language. Record every answer verbatim or in a close paraphrase marked as such. Where the module says **Verify**, ask the person for the document and record whether it is in hand, promised, or unavailable.

Stop the interview and report to the attorney when a **threshold red flag** appears (module and core files mark them): the person is outside the proposed class, a bankruptcy is pending or was filed while the claim existed, the person signed an arbitration agreement or class waiver with the defendant, or a conflict with the firm or an existing client surfaces. Continue only if the attorney says so.

## The adequacy and typicality screen

Run after the questionnaire. Each item is answered Yes / No / Unknown with the supporting fact quoted from the record. The screen tracks Rule 23(a)(3)–(4) and Cal. Code Civ. Proc. § 382 practice; it is a checklist for the attorney, not a legal conclusion.

| # | Screen item | Why it matters |
|---|---|---|
| S1 | Member of the proposed class on the module's membership facts | Standing and typicality |
| S2 | No arbitration agreement, class-action waiver, or release with the defendant (or the person does not know — flag for document review) | Threshold barrier |
| S3 | No bankruptcy pending or filed since the claim arose (a filed claim belongs to the estate unless the trustee abandons it) | Standing |
| S4 | No felony conviction; no prior testimony or litigation that a defendant could use for impeachment (prior class-rep service is not itself a flag — record it) | Credibility, adequacy |
| S5 | No relationship to the firm, its lawyers or staff, or to another named plaintiff that a defendant could call a conflict | Adequacy |
| S6 | No unique defense that would occupy the case (consent given in writing, individual settlement, statute-of-limitations problem on the person's own timeline) | Typicality |
| S7 | Willing and able to serve: understands the duties (respond to discovery, sit for deposition, stay informed, put the class first), available, reachable | Adequacy |
| S8 | Preservation acknowledged: documents and every device used, no deletion or disposal | Evidence |
| S9 | Documents the module lists as **Verify** are in hand or promised | Proof of membership |

## The intake record

Use `references/intake-record-template.md`. One Markdown file, named `intake-record.md`, in the prospect's `_intake/` folder, with collected documents beside it (`documents/`). Sections: identification, case and module, questionnaire answers (core, then module), screen results, red flags, documents collected and outstanding, interviewer and date, next steps. Mark the file `ATTORNEY WORK PRODUCT — PRIVILEGED` at the top.

The record holds personal and, in healthcare matters, medical information. It stays in `_intake/` (later `_control/`); do not copy its contents into case-analysis files, memory, or any summary beyond what the screen needs.

## Recommendation memo

Only when asked. Use the draft-memo skill (`Memorandum.dotx`), one page: who the person is and how they came to the firm; class-membership facts in two sentences; screen results (list only the items answered No or Unknown, with the fact); documents outstanding; a recommendation limited to "proceed to engagement," "proceed once [document] is reviewed," or "do not proceed because [screen item]." No characterization of the person beyond the facts recorded.

## Integration

- **case-evaluation** relies on this record for the named-plaintiff adequacy section; run intake before or alongside evaluation.
- **open-case** moves `_intake/<prospect>/` into the case's `_control/` and creates the preservation-letter task; the intake record's device list feeds the preservation letter.
- **draft-memo** formats the recommendation memo.
- Firm-side forms the questionnaire was built from live in `_system/intake-checklists/` (if kept); the plugin's `references/` files are the working versions.
