---
name: learn
description: Review the current conversation and suggest updates to skills, commands, CLAUDE.md, or other standard protocols based on what was learned. Summarizes proposed changes and waits for user approval before writing any files. Use at the end of a work session to capture corrections, preferences, and workflow improvements.
argument-hint: '<optional: focus area, e.g. "discovery-respond" or "brief style"; or "mine [case] [brief]" to compare a draft with the filed brief>'
---

# Learn Command

**Plugin file paths.** When this skill loads, it shows its base directory. The plugin root is two levels above it (`../..`). A plugin-level path in this file, such as `references/templates/` or `references/brief-writing/`, starts at the plugin root; another skill's files are at `../<skill-name>/`. "Conventions §N" means `../convert-to-word/references/word-document-conventions.md`: open that file directly, find the sections for the document type in its Contents table, and read each cited section in full.

Review the current conversation to identify corrections, preferences, and workflow improvements, then propose updates to BartleBot's skills, commands, or global instructions.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Team Mode

When `_system/firm-settings.md` sets `team.mode: team`, every target in Step 2 except the user's own profile is a shared file, so Step 5 changes:

- **Plugin changes, `word-conventions-pending.md`, `protocols.md`, `CLAUDE.md`:** unless the user is the firm-wide manager, write each approved change as one queue file in `_system/_queue/` (team-mode skill, "Queue a change"; type `plugin`, `protocols`, or `template`; the body is the queue entry in the format above). The firm-wide manager's `/manage-cases` run flags these for review and, once approved, applies them or appends them to `pending-plugin-edits.md`.
- **Case files:** run the team-mode check for the case; queue the change unless the user is its acting manager.
- **The user's own preferences** (email folders, cases followed): edit the user's own profile directly.

## Mining a Filed Brief for Style Pairs

Run this when the user asks to "mine" a brief, to learn from a filed brief, or to compare a draft with what was filed (`/bartlebot:learn mine Smith opposition to MSJ`). It builds before-and-after pairs for the firm's `_system/brief-style-exemplars.md` from the firm's own edits.

1. **Find the two versions.** The "before" is the Markdown draft that convert-to-word archived: look in `_archive/` beside the brief's Word file (`drafts/`, `drafts/<filing>/`, or `work-product/`). If several drafts are archived, use the last one saved before the first Word conversion and say which. The "after" is the filed version: the final `.docx` in the filing folder (a `.docx` reads more cleanly than the filed PDF). If either is missing, say so and stop; do not substitute a later Word draft for the "before" without asking.
2. **Compare.** Run `scripts/compare_draft_to_filed.py <draft> <filed> <report.txt>` from this skill's base directory (`python3 -I -B`). The script runs where the plugin is installed; when the case files are on the user's computer, stage the two files into the session first. Write the report to a scratch location, not the case folder. Report the summary line (paragraphs unchanged, edited, dropped, added).
3. **Read the report in full** and group the edits by lesson. Look for counsel's changes of style and reasoning: sentences rewritten for register; steps of reasoning added; openings changed to state the ruling and the reason; terms redefined or the opponent's terms replaced; cites and parentheticals added; text tightened; characterization added or removed. Set aside changes of fact, of law, and of strategy (arguments cut or added); they are not style.
4. **Propose pairs.** For each lesson, quote one to three pairs exactly: the drafted sentence or short passage, and counsel's version. Prefer short pairs that show one thing. Say how often the pattern appeared. Where counsel's edits contradict a rule in `references/brief-writing/brief-writing-conventions.md`, say so and ask whether the rule should change.
5. **After approval,** add the approved pairs to `_system/brief-style-exemplars.md` under the heading that names the lesson (team mode: firm-wide manager, otherwise the firm queue), noting the brief and date in the file's Sources line. Queue a conventions change only for a lesson that is general and that the user approves as a rule.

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

For each learning, determine where it belongs. The plugin's files are read-only at runtime and are rebuilt in batches, so plugin changes are **queued**, not applied live:

- **Plugin skills, commands, references, and templates** — queue the change in `_system/plugin-builds/pending-plugin-edits.md` (create the file from the format below if it does not exist). This file is the single intake queue for the next plugin build; the build session reads it, applies every entry, and archives it. Never edit the installed plugin directory or a `.claude/skills` duplicate.
- **Firm Word-formatting conventions that must apply before the next build** — append to `_system/word-conventions-pending.md` (the Word skills read it at runtime) AND queue the same text in `pending-plugin-edits.md` so it is folded into `references/word-document-conventions.md` at the build.
- **`_system/protocols.md`** — firm-wide case-management rules the user wants in force immediately. Edit the live file directly (after approval) and queue a matching entry for `references/protocols-template.md` so new installs get it. Where the firm's protocols are split, the contents table in `_system/protocols.md` says which file in `_system/protocols/` holds each section; edit that file.
- **Project `CLAUDE.md`** (root of the BartleBot folder) — broad voice/tone/collaboration rules. Edit directly after approval; queue a matching entry for the `setup` command's CLAUDE.md block.
- **Brief style: before-and-after pairs** — when the session shows counsel rewriting a drafted brief passage (an edited section pasted back, a returned file, or a correction such as "too casual" or "spell this out"), propose saving the pair to `_system/brief-style-exemplars.md`: the drafted sentence or short passage on the left, counsel's version on the right, under the heading that names the lesson (create a heading if none fits). Quote both exactly. Save only pairs that show a point of style or reasoning, not a change of fact or strategy. Write the firm file directly after approval (team mode: firm-wide manager, otherwise the firm queue). If the same lesson recurs across matters and is not already in the plugin's `references/brief-writing/brief-writing-conventions.md`, also queue a rule for it.
- **Case analysis files** (`[case]/`) — case-specific facts or context. Edit directly after approval.

If the argument specifies a focus area, limit the review to learnings relevant to that area.

### Queue entry format (`pending-plugin-edits.md`)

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
3. **Target**: Which file will be edited now, and/or which plugin file the queued entry targets
4. **Proposed text**: The exact text to add, modify, or remove — written out in full so the user can evaluate it

Group changes by target file.

## Step 4: Present Changes for Approval

Present all proposed changes to the user in a clear summary. For each change, show:

> **Learning:** [description]
> **From:** [what the user said/did]
> **Target:** [live file to edit now / plugin file to queue for the next build]
> **Change:** [the exact text]

Then ask:

> "These are the changes I'd suggest based on this conversation. Let me know which ones to proceed with, and whether you'd like to modify any of them."

**Do not write any files until the user approves.** The user may want to approve some changes but not others, or may want to rephrase something before it becomes a permanent instruction.

## Step 5: Apply Approved Changes

After the user approves (all or a subset):

1. For live files (protocols.md or the `_system/protocols/` file that holds the section, CLAUDE.md, case files, word-conventions-pending.md): read the current version, apply the edit, verify the file ends cleanly.
2. For plugin changes: append the queue entry to `pending-plugin-edits.md`. Do **not** rebuild the plugin as part of this command. Rebuilds happen when the user asks for one; that session follows `_system/protocols.md` Section 13 (Plugin Build and Install Audit Protocol) and the `plugin-development` project memory, applies every queued entry, bumps the version, updates `CHANGELOG.md`, and moves the consumed queue file to `plugin-builds/Archive/`.

## Step 6: Summary

After applying changes, present a brief summary:

- Live files updated (with paths)
- Entries queued for the next plugin build (target files and one-line summaries), and how many entries the queue now holds
- Any learnings that were noted but not actionable as file changes (mention these verbally; do not force them into a file if they do not fit naturally)
