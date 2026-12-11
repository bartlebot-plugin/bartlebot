---
name: learn
description: Review the current conversation and suggest updates to skills, commands, CLAUDE.md, or other standard protocols based on what was learned. Summarizes proposed changes and waits for user approval before writing any files. Use at the end of a work session to capture corrections, preferences, and workflow improvements.
argument-hint: '<optional: focus area, e.g. "discovery-respond" or "brief style"; or "mine [case] [brief]" to compare a draft with the filed brief>'
---

# Learn Command

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

Review the current conversation to identify corrections, preferences, and workflow improvements, then propose updates to the firm's protocols and settings and, where the plugin itself should change, pass the suggestion to whoever maintains the plugin.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Who Maintains the Plugin

Read `plugin.updates` in `_system/firm-settings.md` before Step 2. It decides what happens to a learning that the firm's own files cannot hold.

- **`github`** (also when the key or the `plugin:` block is missing): the firm installed BartleBot from GitHub and receives its updates automatically. The firm cannot change the plugin, and the next update would overwrite any change made to it. Follow "GitHub firms" in Step 2: fix the problem in the firm's own files whenever that will solve it, and offer an email to the plugin's maintainer only when a plugin file has to change. Never create or write `_system/plugin-builds/pending-plugin-edits.md`.
- **`developer`**: the firm maintains its own copy of the plugin and builds it (the plugin's author, or a firm that chose to install and modify its own version). Follow "Developer firms" in Step 2: plugin changes are queued for the firm's next build.

If the key is missing and `_system/plugin-builds/pending-plugin-edits.md` exists, ask the user which they are, and offer to record the answer in firm settings.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, every target in Step 2 except the user's own profile is a shared file, so Step 5 changes:

- **`word-conventions-pending.md`, `protocols.md`, `firm-settings.md`, `CLAUDE.md`, and (developer firms) plugin changes:** unless the user is the firm-wide manager, write each approved change as one queue file in `_system/_queue/` (team-mode skill, "Queue a change"; type `plugin`, `protocols`, or `template`; the body is the change in full, for a plugin change in the queue entry format below). The firm-wide manager's `/manage-cases` run flags these for review and, once approved, applies them or, at a developer firm, appends plugin changes to `pending-plugin-edits.md`.
- **GitHub firms, a suggestion for the plugin's maintainer:** nothing is queued. Offer the email draft (Step 5) to the user who ran this skill; it goes out from that user, in their own name.
- **Case files:** run the team-mode check for the case; queue the change unless the user is its acting manager.
- **The user's own preferences** (email folders, cases followed): edit the user's own profile directly.

## Mining a Filed Brief for Style Pairs

Run this when the user asks to "mine" a brief, to learn from a filed brief, or to compare a draft with what was filed (`/bartlebot:learn mine Smith opposition to MSJ`). It builds before-and-after pairs for the firm's `_system/brief-style-exemplars.md` from the firm's own edits.

1. **Find the two versions.** The "before" is the Markdown draft that convert-to-word archived: look in `_archive/` beside the brief's Word file (`drafts/`, `drafts/<filing>/`, or `work-product/`). If several drafts are archived, use the last one saved before the first Word conversion and say which. The "after" is the filed version: the final `.docx` in the filing folder (a `.docx` reads more cleanly than the filed PDF). If either is missing, say so and stop; do not substitute a later Word draft for the "before" without asking.
2. **Compare.** Run `scripts/compare_draft_to_filed.py <draft> <filed> <report.txt>` from this skill's base directory (`python3 -I -B`). The script runs where the plugin is installed; when the case files are on the user's computer, stage the two files into the session first. Write the report to a scratch location, not the case folder. Report the summary line (paragraphs unchanged, edited, dropped, added).
3. **Read the report in full** and group the edits by lesson. Look for counsel's changes of style and reasoning: sentences rewritten for register; steps of reasoning added; openings changed to state the ruling and the reason; terms redefined or the opponent's terms replaced; cites and parentheticals added; text tightened; characterization added or removed. Set aside changes of fact, of law, and of strategy (arguments cut or added); they are not style.
4. **Propose pairs.** For each lesson, quote one to three pairs exactly: the drafted sentence or short passage, and counsel's version. Prefer short pairs that show one thing. Say how often the pattern appeared. Where counsel's edits contradict a rule in `references/brief-writing/brief-writing-conventions.md`, say so and ask whether the rule should change.
5. **After approval,** add the approved pairs to `_system/brief-style-exemplars.md` under the heading that names the lesson (team mode: firm-wide manager, otherwise the firm queue), noting the brief and date in the file's Sources line. Treat a conventions change as a plugin change under Step 2 (queued at a developer firm; an email suggestion at a GitHub firm), and only for a lesson that is general and that the user approves as a rule.

The comparison report and the pairs are the firm's work product. Nothing from them goes into the plugin.

## Step 1: Analyze the Conversation

Read through the full conversation and identify:

1. **Corrections** — Where the user corrected a mistake, wrong assumption, or bad default behavior. These are the highest priority because they prevent the same mistake from recurring.
   - Legal standards applied incorrectly (e.g., wrong rules of procedure, wrong deadline calculation)
   - Incorrect format or structure
   - Wrong tone, style, or level of detail

2. **Preferences** — Where the user expressed a preference for how work should be done, even if the prior approach was not technically wrong.
   - Tone and style preferences (e.g., "more formulaic," "less persuasive")
   - Workflow preferences (e.g., "show me the chart before drafting," "don't ask, just do it")
   - Format preferences (e.g., prose not bullet lists, no bold subheadings)

3. **Missing steps** — Where a step was needed but not part of any existing protocol.
   - Filing or organizing steps that were improvised
   - Verification or review steps that should be standard
   - Information-gathering steps that were missing

4. **New knowledge** — Substantive legal or procedural knowledge that should inform future work.
   - Jurisdiction-specific rules (e.g., "general objections are disfavored in federal court")
   - Practice-area conventions (e.g., "RFP responses don't need verification in federal court")
   - Client or case-specific facts that should be recorded in case files

## Step 2: Identify Where Changes Should Go

For each learning, determine where it belongs. The plugin's files are read-only at runtime, so nothing is ever written to the installed plugin directory or to a `.claude/skills` duplicate.

**Carry a workflow change through.** A change to how a piece of work is done (a step, the order of steps, a default, a limit, a report format) is rarely stated in one place. Before drafting, search for every place that restates the old rule: the other skills and the plugin's `references/`, the protocols and firm settings, the project `CLAUDE.md`, the scheduled-task prompts in `_system/scheduled-task-prompts/`, and the setup skill's copy of any prompt or template. Propose the change for each place in the same run, one entry per file, and list in the summary the copies found. A copy this run cannot change is not skipped: a scheduled task's stored prompt is given to the user as the sentence to paste, and at a GitHub firm a plugin file goes in the suggestion email. Never leave the old rule standing in one file while another says the opposite.

### Firm files (every firm)

These are the firm's own files. Edit them directly after approval (team mode: see above).

- **`_system/protocols.md`** — firm-wide case-management rules, forum rules, and standing instructions about how a skill should do its work at this firm. Where the firm's protocols are split, the contents table in `_system/protocols.md` says which file in `_system/protocols/` holds each section; edit that file.
- **`_system/firm-settings.md`** — a value a skill reads from firm settings (names, addresses, calendars, the task app, template defaults, the People table).
- **`_system/word-conventions-pending.md`** — firm Word-formatting rules. The Word skills read it at runtime in addition to the plugin's conventions, and where the two differ the firm's file controls. Add each rule as a numbered section with the date and who announced it.
- **`_system/templates/`** — a firm template always wins over the plugin's template of the same name. A template that needs to change is fixed in the firm's copy.
- **Project `CLAUDE.md`** (root of the BartleBot folder) — broad voice/tone/collaboration rules.
- **Brief style: before-and-after pairs** — when the session shows counsel rewriting a drafted brief passage (an edited section pasted back, a returned file, or a correction such as "too casual" or "spell this out"), propose saving the pair to `_system/brief-style-exemplars.md`: the drafted sentence or short passage on the left, counsel's version on the right, under the heading that names the lesson (create a heading if none fits). Quote both exactly. Save only pairs that show a point of style or reasoning, not a change of fact or strategy. Write the firm file directly after approval (team mode: firm-wide manager, otherwise the firm queue).
- **Case analysis files** (`[case]/`) — case-specific facts or context.

### GitHub firms (`plugin.updates: github`)

1. **Try the firm files first.** Most corrections and preferences can be solved there: a rule in the protocols, a setting, a Word convention, a firm template, a line in `CLAUDE.md`. If a change to one of them will solve the issue, propose that change and nothing else.
2. **A plugin file has to change** when the fix cannot be made in a firm file: a skill's steps are wrong or missing, a script has a bug, a plugin template or reference is defective for every firm, or a feature does not exist. Do not queue anything. In Step 4, offer to draft an email to **hello@bartlebot.com** with the suggested change (format below). If a rule in a firm file would work around the problem until an update arrives, propose that too and say it is a workaround.
3. A lesson that is the firm's own preference, and would not suit other firms, is never a plugin suggestion. It belongs in a firm file.

**The email.** Subject: `BartleBot suggestion: <skill or file> — <one-line summary>`. Body, in this order: the plugin version (from the plugin's `.claude-plugin/plugin.json`); the skill or file concerned; what happened and what should have happened, in two or three sentences; the suggested change, written as finished text where possible; whether a firm-file workaround is in place. Write it generically. It leaves the firm, so it names no client, case, party, judge, or opposing counsel, quotes no case document or draft, and carries nothing privileged or confidential; use fictional names (Smith v. Acme Corp., Jane Roe) in any example. One email per run; put several suggestions in one message under separate headings.

### Developer firms (`plugin.updates: developer`)

- **Plugin skills, commands, references, and templates** — queue the change in `_system/plugin-builds/pending-plugin-edits.md` (create the file from the format below if it does not exist). This file is the single intake queue for the next plugin build; the build session reads it, applies every entry, and archives it.
- **Firm Word-formatting conventions that must apply before the next build** — append to `_system/word-conventions-pending.md` AND queue the same text in `pending-plugin-edits.md` so it is folded into `references/word-document-conventions.md` at the build.
- **`_system/protocols.md`** and **project `CLAUDE.md`** — after editing the live file, queue a matching entry for `references/protocols-template.md` or the `setup` skill's CLAUDE.md block so new installs get it.
- **Brief style** — if the same lesson recurs across matters and is not already in the plugin's `references/brief-writing/brief-writing-conventions.md`, also queue a rule for it.
- Keep firm data out of queued plugin text: no firm person, client, case, or account. Firm facts go in the firm files above.

If the argument specifies a focus area, limit the review to learnings relevant to that area.

### Queue entry format (`pending-plugin-edits.md`; developer firms only)

```markdown
## <target file path, relative to plugin root> — <one-line summary>

Requested by <initials>, <YYYY-MM-DD>. Source: <what the user said or did>.

<The exact text to add, replace, or delete, with enough surrounding context to locate it. Write it as the finished plugin text, not as a description of the change.>
```

One entry per target file. If an entry for the same file and topic already exists, amend it rather than adding a duplicate.

## Step 3: Draft Proposed Changes

For each proposed change, prepare:

1. **What changed**: A concise description of what was learned
2. **Source**: What the user said or did that prompted the change (quote or paraphrase)
3. **Target**: Which firm file will be edited now; for a plugin change, the plugin file concerned and whether it will be emailed to the maintainer (GitHub firm) or queued (developer firm)
4. **Proposed text**: The exact text to add, modify, or remove — written out in full so the user can evaluate it

Group changes by target file.

## Step 4: Present Changes for Approval

Present all proposed changes to the user in a clear summary. For each change, show:

> **Learning:** [description]
> **From:** [what the user said/did]
> **Target:** [firm file to edit now / plugin suggestion to email to hello@bartlebot.com / plugin file to queue for the next build]
> **Change:** [the exact text]

Then ask:

> "These are the changes I'd suggest based on this conversation. Let me know which ones to proceed with, and whether you'd like to modify any of them."

At a GitHub firm with a plugin suggestion, show the full text of the proposed email and ask whether to save it as a draft in the user's mailbox.

**Do not write any files or create any draft until the user approves.** The user may want to approve some changes but not others, or may want to rephrase something before it becomes a permanent instruction.

## Step 5: Apply Approved Changes

After the user approves (all or a subset):

1. For firm files (protocols.md or the `_system/protocols/` file that holds the section, firm-settings.md, CLAUDE.md, case files, word-conventions-pending.md, brief-style-exemplars.md): read the current version, apply the edit, verify the file ends cleanly.
2. **GitHub firm, plugin suggestion:** if the user accepted the offer, create the email as a **draft** in the user's mailbox with the connected email tool (Outlook or Gmail, whichever the user has), addressed to hello@bartlebot.com, with the text the user approved. **Never send it**; the user reads it and sends it. Tell the user the draft is in their Drafts folder. With no email connector, give the subject and body in the reply for the user to paste into an email. If the user declined, do nothing more with the suggestion.
3. **Developer firm, plugin change:** append the queue entry to `pending-plugin-edits.md`. Do **not** rebuild the plugin as part of this command. Rebuilds happen when the user asks for one; that session follows `_system/protocols.md` Section 13 (Plugin Build and Install Audit Protocol), applies every queued entry, bumps the version, updates `CHANGELOG.md`, and moves the consumed queue file to `plugin-builds/Archive/`.

## Step 6: Summary

After applying changes, present a brief summary:

- Firm files updated (with paths)
- GitHub firm: whether an email to hello@bartlebot.com was drafted (and that it has not been sent), or the text given to paste
- Developer firm: entries queued for the next plugin build (target files and one-line summaries), and how many entries the queue now holds
- Any learnings that were noted but not actionable as file changes (mention these verbally; do not force them into a file if they do not fit naturally)
