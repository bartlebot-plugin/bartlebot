# Client Email — Complaint Filed (Template)

**Use:** Send to each named plaintiff when a class action complaint is filed (protocols § 5.1A). Attach the file-stamped complaint. Fill every `{placeholder}`. Keep or delete each `[OPTIONAL]` block based on the case, tailor it to the facts, then remove the bracket labels.

**Source:** the firm's standard new-client advice (plugin default, 10/5/2026). A firm's own copy in `_system/templates/` takes precedence.

---

**To:** {client email}
**Subject:** {Short Caption}: Complaint Filed

{Client First Name},

Attached for your files is the filed Complaint in your case. We filed it on {date} in the {court}. [OPTIONAL — case number or judge not yet assigned: The court will assign {a permanent case number and a judge} in the coming days, and I will send them to you when we have them.] If you have any questions about it, don't hesitate to give me a call.

**What happens next**

We will serve {Defendant} with the complaint[OPTIONAL — federal: , or ask {Defendant} to accept service voluntarily]. {Defendant} then has {response period} to respond to the complaint. {Defendant} may respond with a motion to dismiss rather than an answer. If it does, the briefing on that motion will take several months, and I will keep you informed as it develops.

**Preserving evidence**

As the case goes forward, please remember to pay special attention to Section {3.1} of our fee agreement, "{Your Duties as Class Representative}," and note that it is important for you to keep any evidence or documents, including receipts, news articles, email, and any other electronic documents or communications relevant to the case. If you have any doubt about whether something might be relevant, keep it. Please do not reorganize or delete anything you already have; the form the documents are in today is part of what makes them useful. If you don't have a convenient place to store documents, you can send me copies or originals for safekeeping. Also, when you send me documents, please send at least one original without any markings or notations. If you'd like to flag something on the document for me, you can use a Post-It note on the original or make a copy to mark up.

[OPTIONAL — client still deals with the defendant: Please also send me a copy of any communication you receive from {Defendant} from now on.]

If you have emails that are relevant to the case in any way, please keep them in a separate folder. To forward them to me, select all the messages, right-click, and choose "Forward." This will attach all the messages to a single email to me. It's important to send emails to me as attachments instead of forwarding individual emails. This preserves as much information as possible about how the email was originally sent. If you don't see that option in your email program, please contact me to talk about the best way for us to collect your emails.

**Public statements and contact with {Defendant}**

The complaint is now a public record. Reporters, other {members of the public affected}, and {Defendant}'s lawyers can all read it. Please do not make any public statements about this case, including on social media, online forums, review or complaint sites, or in comments on news coverage. If a reporter or anyone else outside the firm contacts you about the case, do not comment; refer them to me.

Please do not say anything about the case to anyone who works for {Defendant}. If {Defendant} or its lawyers contact you about the case, do not respond; send the communication to me. [OPTIONAL — client still deals with the defendant: You can continue to handle routine matters with {Defendant}, but do not discuss the lawsuit or the issues in it.]

All of your communications with me or others at {Firm Name} are protected by attorney-client privilege, meaning {Defendant} will not be allowed to get copies of them or ask you about them. Statements you make to third parties, however, will be subject to discovery if the case gets to that stage. Keep in mind that even private communications (e.g., with your friends and family) could be discoverable, and you should never convey legal advice I've given you or discuss case strategy with anyone but me or others at {Firm Name}. Your best bet is to stick to straightforward facts if you talk about the case at all, and if you have any question about what is appropriate, ask me.

[OPTIONAL — class membership depends on the client's current status: **Talk to me before changing your relationship with {Defendant}.** The class is defined as {class definition in plain terms}. Your ability to represent the class depends on your remaining in that group. Please do not make any change that could take you out of the class, such as {example tailored to the case}, without calling me first.]

[OPTIONAL — client has continuing obligations to the defendant: **Keep meeting your existing obligations.** Continue to {perform the client's ongoing obligations} as usual while the case is pending. Please do not change what you do in response to the lawsuit without talking to me first.]

[OPTIONAL — client has pursued or may pursue other remedies: **Talk to me before taking other action on this dispute.** Please do not file any complaint, claim, or other proceeding about the matters in this case, with any agency, company, or court, without talking to me first. If you receive a response to anything you filed before, send me a copy.]

Thanks, and I look forward to working with you on this matter.

{Signature}

---

## Drafting Notes — not part of the email

- **Response periods for "What happens next":** use the forum's answer deadline, from the case's `court-procedures/` folder, `_system/protocols.md`, or research ({verify} if not confirmed). Examples:
  - E.g., federal court: 21 days after service, or 60 days after a waiver request is sent if the defendant waives service (Fed. R. Civ. P. 12(a)(1)).
  - E.g., California state court: 30 days after service (Code Civ. Proc. § 412.20(a)(3)).
  - E.g., Texas district or county court: 10:00 a.m. on the Monday after 20 days from service (Tex. R. Civ. P. 99(b)).
  - Other forums: find the rule; until confirmed, {verify}. Add the service deadline (e.g., "We have until {date} to complete service") only after it is calendared.
- **Fee agreement section:** confirm the section number and title against the executed agreement in `engagement/`. The current firm template uses § 3.1, "Your Duties as Class Representative."
- **Optional blocks:** each is a general statement to adapt to the facts. Use the class-membership block whenever the class definition turns on a status the client could lose, and name the specific step that would end it. Use the continuing-obligations block when the client must keep performing under an ongoing relationship with the defendant. Use the other-remedies block when the client has filed, or might file, complaints or claims elsewhere about the same dispute. Delete any block that does not fit.
- **Before sending:** run the current-date check (protocols § 15.3), attach the file-stamped complaint, and save a copy to the case's `correspondence/`.
