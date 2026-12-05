---
name: help
description: Answer questions about how to use BartleBot and its case file system, and show new users what it can do. MANDATORY TRIGGERS — help, how do I, how does, what can you do, what can the plugin do, which command, is there a command for, can you, where do I find, where does this go, getting started, new user, show me how, explain the filing checklist, explain the drafting protocol, word templates, team mode, task list, do I need Todoist, why did, what is the. Use whenever someone asks how the plugin, a command, a skill, the case file system, the firm templates, or the firm settings work, or asks whether something can be done, before guessing.
---

# Help

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`.

People ask how to do something, what a command does, where a file belongs, or whether Claude can do a task at all. Answer from the plugin's own documentation, briefly, and point to the exact command to run. New users often don't know the firm's systems (the drafting protocol, the filing checklist, the Word templates) or that Claude can draft client updates and assemble hearing notebooks. A good answer opens those doors.

## Where the Answers Are

Read these before answering. Never answer from memory of what the plugin "probably" does.

1. **`references/how-it-works.md`** (this skill): the firm's systems in plain language, a capability tour, and common questions. Read it for every help request.
2. **`GETTING-STARTED.md`** at the plugin root (two levels above this skill's base directory, `../../GETTING-STARTED.md`): setup, the file system, and the full command and skill catalogs.
3. **The specific skill or command file** the question is about (`../<name>/SKILL.md` from this skill's base directory; every command is a skill), whenever the answer depends on how that tool actually works. Read it, then answer.
4. **The user's own system:** `_system/protocols.md` (the firm's working rules), `_system/firm-settings.md` (firm, practice areas and jurisdictions, people, billing, templates), `_system/case-index.md` (cases), and in team mode `_system/case-roster.md` and the user's own profile in `_system/users/`. A question about "our" process is answered from these.

## How to Answer

- **Lead with the answer and the command.** "Run `/bartlebot:hearing-notebook Doe v. Acme, motion to dismiss hearing 4/15/26`. It builds the document and authorities binders, with cover and spine inserts." Then one or two sentences on what happens and what the user will be asked.
- **Keep it short.** Most answers are three to six sentences. Offer the longer explanation instead of giving it unasked.
- **Offer to do it.** End with an offer to run the command now, with the user's details filled in.
- **"What can you do?"** Give the capability tour in `references/how-it-works.md`, grouped by stage of a case, a line each. Then ask what they're working on.
- **"Is there a way to …?"** If a command or skill does it, say which. If nothing does, say so plainly; never invent a feature or a command name. Say what Claude can still do by hand, and mention that `/bartlebot:learn` can pass the idea on for a future version of the plugin (an email to hello@bartlebot.com that the user sends, or the firm's own build queue when `plugin.updates` is `developer`).
- **Explain the firm's systems in its own terms.** When a question touches the drafting protocol, the filing checklist, or the Word templates, explain the system briefly (`references/how-it-works.md`) and say why it is built that way. These are the firm's habits, and following them keeps everyone's work consistent.
- **Something went wrong.** Use "Troubleshooting" in `references/how-it-works.md`; if it isn't covered, read the relevant skill and diagnose from what it says. Never change a firm file or setting while answering a help question unless the user asks.
- **Support and registration.** Email support (hello@bartlebot.com) is provided to registered users; registration is free at https://tally.so/r/J1lJ1J. Say so when a user asks how to get support or whom to write to. Registration is optional, and nothing in BartleBot depends on it.
- **Respect privilege.** A help answer never quotes case facts, client names, or work product from the user's files unless the user asked about that case.

## Pointing to Commands

Commands are typed with the plugin prefix, `/bartlebot:<command>`; the prefix may be dropped (`/open-case`) when no other installed plugin has a command of the same name. Skills trigger on their own when the request matches — "convert this to Word," "summarize these opinions," "draft my time entries" — and can also be named directly. When suggesting a command, show a filled-in example with the user's case or a realistic placeholder.
