---
name: case-view
description: Generate an ad hoc, filterable HTML view of a case's chronology or docket from the tagged Markdown case files — a mini-chronology on one issue or witness, a docket summary limited to dispositive motions, discovery motions, pleadings, or settlement filings, or a date-bounded slice of either. MANDATORY TRIGGERS — mini chron, mini-chronology, mini chronology, chronology on [issue/witness], chron for [witness], docket summary of [category], filtered docket, dispositive motions summary, discovery motions summary, pleadings summary, timeline view, case view, show me the chronology, show me the docket, what happened on [issue], everything [witness] touched. Reads 02-chronology.md and 07-procedural-history.md; never writes to them. Output is a self-contained HTML artifact, not a saved file, unless the user asks for a copy.
argument-hint: '<case> [chron|docket] [issue/witness slugs, docket categories, party, date range, "hot"]'
---

# Case View

## Running This Skill

Build a filtered view of a case's chronology or docket.

The user's instructions for this run are in the request that invoked this skill. When the skill is typed as a command, they appear after this file as ARGUMENTS.

## Steps

1. Follow the Procedure section below.
2. Resolve the case from the argument and `_system/case-index.md`.
3. If the argument names a witness or issue, read the Tag Legend in the case's `02-chronology.md` and match to an existing slug. If no slug matches, stop and show the legend — do not guess.
4. If the argument names a docket category, it must be one of: `pleading`, `dispositive`, `class-cert`, `discovery`, `discovery-motion`, `settlement`, `scheduling`, `venue`, `trial`, `appeal`, `admin` (protocols §17.1). Map plain language to these ("MTDs" → `dispositive`; "motions to compel" → `discovery-motion`; "the complaints" → `pleading`).
5. If the source file is untagged, offer to backfill per protocols §17.5 before generating.
6. Run `scripts/build_view.py` (in this skill's base directory) with the preset, publish the result with the session's artifact tool, and report the match count in one sentence.

## Examples

- `/bartlebot:case-view Prime docket settlement` → docket entries tagged `settlement`, newest first
- `/bartlebot:case-view Acme chron merger-agreement` → chronology rows tagged with that issue
- `/bartlebot:case-view Acme chron @smith` → everything tagged to the witness slug `smith`
- `/bartlebot:case-view Acme docket Court 2026-01-01..` → everything the Court issued since Jan 1, 2026
- `/bartlebot:case-view Prime hot` → HOT chronology entries only

---

## What this does

The case-analysis files stay in Markdown (see `_system/protocols.md` §17 for why). This skill turns the **tagged tables** in `02-chronology.md` and `07-procedural-history.md` into a formatted, interactive HTML page — pre-filtered to what the user asked for, with the filters still live so the reader can widen or narrow the view without asking for another build.

The page is generated ad hoc and is disposable. The Markdown is the source of truth; the view is a lens on it.

## Inputs

- `02-chronology.md` — Timeline table with `Issues` and `Witnesses` columns, plus the file's Tag Legend.
- `07-procedural-history.md` — Docket Summary table with a `Category` column (fixed vocabulary: `pleading`, `dispositive`, `class-cert`, `discovery`, `discovery-motion`, `settlement`, `scheduling`, `venue`, `trial`, `appeal`, `admin`). The parser reads **every** table under a heading containing "Docket Summary" (a case with parallel federal and state actions keeps separate tables); each row is labeled with its enclosing H2 as the forum, shown under the party and filterable when more than one table is present. `Dkt.` and `Doc. No.` are both accepted as the docket-number column. Template placeholder rows (`[YYYY-MM-DD]`, `{Need full docket}`) are skipped.
- `00-master-summary.md` — read only for the masthead (caption, case number, court).

If the requested file has no tag columns (a case created before §17), stop and offer to backfill tags first (§17.5). A view of an untagged file is just the table again; don't produce it silently.

## Procedure

1. **Resolve the case.** Identify the case folder from the user's words and the `_system/case-index.md`. Read `00-master-summary.md`.
2. **Translate the request into a preset.** Map what the user said onto the script flags:
   - a witness or issue → `--dataset chron --issues x` / `--witnesses y` (slugs must exist in the file's Tag Legend — read the legend; if there is no slug for what they named, say so and offer the nearest legend entries, do not guess)
   - a docket category ("dispositive motions", "discovery motions", "the pleadings") → `--dataset docket --categories ...`
   - a party ("everything the Court has issued") → `--filed-by Court`
   - a period → `--from` / `--to`
   - "hot"/"key" events → `--hot`
   - a free phrase ("anything about the release") → `--q release`
   - no filter at all ("show me the docket") → dataset only
3. **Get the files where the script can read them.** Stage `02`/`07` (and `00`) into the container, or run the script on the user's machine with the plugin's script path — whichever the session supports. Do not retype table contents.
4. **Run** `scripts/build_view.py` (in this skill's base directory) (template: `view-template.html` in the same base directory) with the preset, `--title` (short, specific: "Acme — settlement docket", "Widget — chron on the merger agreement"), and `--out` to a working path. The script prints a JSON report:
   - exit 0 — proceed
   - exit 2 — a requested slug or category is not in the file. Report exactly which and stop; do not publish a view that silently ignores a filter.
   - `warnings` lists untagged files — surface them.
5. **Publish** the HTML with the session's artifact tool (resolve its name from the live tool list — it has been renamed across Cowork versions). Title = the `--title`. Description = the filter in one sentence. Favicon on first publish only. Do not also send the file as a download unless asked.
6. **Report** in one or two sentences: how many entries matched out of how many, and any untagged rows or missing slugs. No recap of the page's contents — the user can open it.

## Standing case views (stored locally)

Each case folder also keeps a standing, unfiltered page at its top level: `_Docket and Chronology.html` (the underscore sorts it above the numbered files) (both tabs, opening on the Docket tab; all filters live; source links clickable: documents open directly, notes open in Obsidian). `00-master-summary.md` links to it just below its first heading, and the Case Dashboard's Overview tab copies its path. Nothing from it is copied to the dashboard. It is built by `scripts/build_case_views.py` (runtime copy `_system/scripts/case-view/`), never published to claude.ai, and loads nothing from the network (the template's web-font link is stripped; system fonts are used), so privileged material stays in the firm's storage (11/4/2026). The page shows the date it was built and is rewritten only when its data changed.

Rebuild a case's page after any edit to its `02-chronology.md` or `07-procedural-history.md`:

```
python3 "<BartleBot folder>/_system/scripts/case-view/build_case_views.py" "<BartleBot folder>" --case <Case-Folder>
```

Without `--case` it rebuilds every active case; the weekly link-check run does that. Never hand-edit the page. Ad hoc filtered views (the procedure above) are unchanged; when the request concerns privileged material and the user has not asked for a claude.ai page, save the filtered view locally under `work-product/` (below) instead of publishing it, built with `--link-base ../ --vault "<vault.name>"` so its source links work. A view published to claude.ai omits `--link-base`; its links show as text.

The builder reports any page still at an old location (`views/<Case> - Chronology and Docket.html`, or `<Case> - Chronology and Docket.html`, `00 Chronology and Docket.html`, or `_Chronology and Docket.html` at the case's top level); move it to `_to_delete/` in the BartleBot folder.

## Saving a copy

Only when asked. Save to `[Case]/work-product/YYYY-MM-DD_view_<slug>.html`. Never into `02`/`07`, never as a replacement for them, and never as a `.md` file that could be mistaken for a case-analysis file.

## Design of the page (for maintainers)

`view-template.html` is a single self-contained page with `{{PAGE_TITLE}}` and `{{VIEW_JSON}}` tokens. Data shape:

```
{ case: {shortName, caseNo, court, caption}, title, subtitle, generated, sourceFiles,
  preset: {dataset, categories[], issues[], witnesses[], filedBy[], from, to, hot, q, sort},
  legend: {issues: {slug: {label, desc}}, witnesses: {...}},
  chron:  [{date, event, significance, source, issues[], witnesses[], hot}],
  docket: [{date, entry, filedBy, significance, categories[], hot}] }
```

- Both datasets ship in the page when both files exist; the tab bar switches between them. The preset only sets the starting state; `--start chron|docket` picks the opening tab when the preset filters one dataset but the reader should land on the other.
- Filed By is normalized to `Plaintiffs` / `Defendants` / `Court` / `Joint` / `Third Party` by `party_group()`; a two-party case that names the parties (Acme, Roe) keeps the names.
- Filters are additive within a group (any of the selected categories) and intersecting across groups.
- Cell text supports the inline Markdown the case files actually use (`**bold**`, `*italic*`, `` `code` ``, `[text](path)`); everything else is escaped. A link becomes clickable when the view data carries `link: {base, vault}` (paths in the case files are relative to the case folder; `base` is the page's path back to it; `.md` targets open through `obsidian://`); without `link` it renders as its text alone. Placeholders like `{verify}` render as plain text so they stay visible.
- `**[HOT]**` in the Event cell becomes a HOT badge and a left rule; it is stripped from the text.
- Print stylesheet hides the rail; the page prints as a clean chronology.
- Category colors are one muted family — semantic, not decorative; add a `--c-<slug>` token in both theme blocks if the vocabulary ever grows.

## Anti-patterns

- Generating a view from an untagged file and calling it filtered.
- Fuzzy-matching a witness name to a slug ("Smith" → `smithson`). Ask.
- Hand-editing the HTML to "fix" an entry. Fix the Markdown row, regenerate.
- Publishing a standing view to claude.ai, or keeping one anywhere but the top level of the case folder. The standing page is local and rebuilt by script; it never drifts because it is regenerated from the Markdown.
