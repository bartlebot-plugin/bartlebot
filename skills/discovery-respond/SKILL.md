---
name: discovery-respond
description: Analyze incoming discovery documents (requests for production, interrogatories, requests for admission) in the inbox. Creates calendar deadlines and todo tasks for response dates. Generates a summary chart of each request with suggested objections and categories of documents to collect for production. After user review and approval of the chart, drafts written responses.
argument-hint: '<optional: specify which discovery set to analyze, or case name>'
---

# Respond to Discovery Command

Analyze discovery requests received from opposing parties and prepare a response framework.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, run the team-mode skill's "Before Any Write" check for the case before calendaring the response date or saving the chart and responses. If the user is not the case's acting manager, queue each case-file update and document filing instead, add calendar entries and tasks only after the duplicate check with a NOTICE, and tell the user what was queued and who will apply it. The chart and draft responses are new files and are written as usual. Solo mode: no change.

## Step 1: Locate Discovery Documents

1. Check the `_inbox` folder for discovery documents (requests for production, interrogatories, requests for admission).
2. If the argument specifies a particular document or case, locate that instead.
3. Read each discovery document completely.
4. Check the case folder and related case folders for any **prior discovery responses** that can serve as a style and format template. If the user specifies a reference, use that.

## Step 2: Identify Key Information

For each discovery set, extract:

1. **Propounding party** and **responding party**
2. **Case name and number**
3. **Court and jurisdiction** — Determine whether this is federal or state court. This affects objection standards, verification requirements, and response format.
4. **Type of discovery** (RFPs, interrogatories, RFAs, or combination)
5. **Date served** and **method of service**
6. **Response deadline** — Calculate under the forum's rules. Find them in the case's `court-procedures/` folder, `_system/protocols.md`, or `_references/`; if they are not there, research them or ask the user. Add any extension for the method of service the forum allows, apply any local rule, scheduling order, or stipulation, and flag the computation for attorney review. Examples:
   - E.g., in California state court: 30 days from service, extended 5 calendar days for service by mail within California (CCP § 1013) and 2 court days for electronic service (CCP § 1010.6 — {verify current subdivision; the electronic-service extension was renumbered in the 2023 amendments})
   - E.g., in federal court: 30 days from service (Fed. R. Civ. P. 33(b)(2), 34(b)(2)(A), 36(a)(3)). **No extra days for electronic service** — the 2016 amendment removed electronic service from Rule 6(d); the 3-day addition applies only to service by mail, by leaving with the clerk, or by other consented means under Rule 5(b)(2)(C), (D), or (F). Flag for attorney review any local rule or stipulation that alters this.
   - Note any agreements to extend
7. **Number of requests** and whether they exceed limits requiring a declaration
8. **Review all definitions and instructions** in the discovery requests — identify any that are inconsistent with ordinary meaning, the Complaint's definitions, or the applicable rules of procedure

## Step 3: Create Calendar Deadlines and Todos

Follow the **Calendaring Protocol** in `_system/protocols.md` Section 11.

1. **Propose calendar entries** for the response deadline (our deadline on the Deadlines calendar, titled `[Nickname] - [Discovery Type] Responses Due`). Present the Section 11 confirmation table and wait.
2. **Create todo items** per the **Task Protocol** in `_system/protocols.md` Section 12. Present the Section 12 confirmation table and wait:
   - "Review [discovery type] from [party] in [case name]" — due 7 days before deadline
   - "Draft responses to [discovery type] in [case name]" — due 5 days before deadline
   - "Contact client to collect information and documents for [discovery type] responses" — due at least **14 days** before deadline (see Step 5.5 for client input details)
   - "Finalize and serve [discovery type] responses in [case name]" — due on deadline
3. **Flag if deadline is within 14 days** — highlight prominently.

## Step 4: Generate Summary Chart

Create a Markdown table analyzing each request. The chart should include:

| # | Request Text (Summary) | Suggested Objections | Responsive? | Document Categories to Collect |
|---|----------------------|---------------------|-------------|-------------------------------|
| 1 | [concise summary] | [applicable objections] | Yes/No/Partial | [what to look for] |

### For each request, analyze:

**Suggested Objections** — Select from standard objections as applicable:
- Overbroad (time, scope, or subject matter)
- Unduly burdensome
- Vague and ambiguous (identify the ambiguous terms)
- Not relevant or proportional to the needs of the case (Fed. R. Civ. P. 26(b)(1))
- Calls for privileged information (attorney-client, work product, other)
- Calls for trade secrets or proprietary information
- Duplicative of prior requests
- Premature (e.g., expert discovery before expert designation)
- Compound (for interrogatories exceeding the limit)
- Assumes facts not in evidence (for RFAs)
- Information in propounding party's own possession
- Invasion of privacy (state constitutional, HIPAA considerations)
- Inconsistent definitions/instructions (flag specific terms that exceed the obligations imposed by the forum's rules — e.g., the Federal Rules or the California Code of Civil Procedure)

**Document Categories to Collect** — For each request that is at least partially responsive, suggest:
- Types of documents likely to exist
- Where to look for them (client files, email, databases, third parties)
- Custodians likely to have responsive documents
- Date ranges to search

## Step 5: Save and Present the Chart for Review

Save the summary chart as a Markdown file in the case working directory:
- Filename: `YYYY-MM-DD_Discovery_Response_Chart_[DiscoveryType]_[Set#].md`

Present the chart to the user and **STOP. Wait for user input.** The user may want to:
- Correct or adjust the objection strategy for specific requests
- Add or remove document categories
- Change whether certain requests are responsive
- Provide additional context or instructions

Ask:

> "Here is the summary chart. Please review and either (1) tell me what changes to make, or (2) instruct me to proceed with drafting the formal responses."

**Do not proceed to Step 5.5 or Step 6 until the user explicitly instructs you to.**

## Step 5.5: Identify Client Input Needs

Before drafting, assess whether any responses require information or documents from the client:

1. **For interrogatories**: Identify questions that require factual information only the client can provide (e.g., specific dates, details of events, identification of individuals). Flag these with `{CLIENT INPUT NEEDED: [description of what is needed]}` placeholders.

2. **For RFPs**: Identify document categories where the client needs to search their own files, emails, or records. Compile a list of what to request from the client.

3. **For RFAs**: Identify admissions that require client verification of facts.

4. **Create a client information request list** — a clear, organized list of what is needed from the client, grouped by request number. Save as:
   - Filename: `YYYY-MM-DD_Client_Information_Request_[DiscoveryType]_[Set#].md`

5. **Create a todo item**: "[Nickname] - Contact client to collect information for [discovery type] responses" — due at least **14 days before** the response deadline.

6. **In draft responses**, use `{CLIENT: [description]}` placeholders wherever client input is needed. The draft should be as complete as possible around these placeholders so that once client input is received, the responses can be finalized quickly.

## Step 6: Draft Formal Responses

After the user has reviewed and approved (or edited) the chart, draft formal written responses.

### Definitions and Instructions Objections

Always include a section in the General Objections addressing definitions and instructions. Object to any definitions or instructions that are inconsistent with the ordinary meaning of the terms, the definitions in the Complaint, or the applicable rules of procedure. State this objection specifically.

### Federal Court Considerations

In federal court:
- **General objections are disfavored** and courts often strike them. Do not rely on general objections alone to preserve any objection. Every objection worth preserving must be stated specifically in response to the individual request, with grounds explaining *why* the request is overbroad, burdensome, irrelevant, etc.
- **RFP responses do not require verification.**
- **Interrogatory responses require verification** under Fed. R. Civ. P. 33(b)(3). Include a verification section for interrogatory responses only.

### Tone and Style

Discovery responses are **formulaic legal documents**, not persuasive briefs. The tone should be **measured and professional**:
- State objections concisely. Specify grounds (why overbroad, why burdensome, why irrelevant) but do not argue at length or try to persuade the opposing party.
- Do not explain at length what is or is not relevant — doing so could concede positions or pin us down to arguments we may not want to maintain later.
- Do not concede that specific information is relevant.
- Use standard formulaic response language:
  - "Plaintiff will produce non-privileged documents responsive to this request."
  - "Following a reasonable search, Plaintiff has no responsive documents."
  - "Plaintiff will not produce documents in response to this request."
  - "Plaintiff will not search for or produce documents in response to this request."
  - "Subject to and without waiving the foregoing objections..."
- Objections should be in prose paragraphs, not bullet-point lists.
- Avoid emphatic or argumentative language. No "STRENUOUSLY OBJECTS" or bold subheadings within individual objections.

### Format

1. Include a Preliminary Statement preserving rights.
2. Include General Objections to Definitions and Instructions (with specific subsections for scope/burden, privilege, information in defendant's possession, privacy, and definitions/instructions).
3. For each request: state the request, state specific objections with grounds, and state the response using formulaic language.
4. Include appropriate signature blocks and certificate of service with placeholders.
5. Save as a separate Markdown file in the case working directory:
   - Filename: `YYYY-MM-DD_DRAFT_Responses_to_[DiscoveryType]_[Set#].md`

## Step 7: File and Organize

1. File the incoming discovery documents into the appropriate case subfolder (e.g., `[case]/discovery/`).
2. Move processed documents from `_inbox` to `_processed`.
3. Update the case's discovery status file if one exists.
