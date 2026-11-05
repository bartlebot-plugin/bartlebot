---
name: case-view
description: Generate an ad hoc, filterable HTML view of a case's chronology or docket — a mini-chronology on an issue or witness, or a docket summary limited to a category (pleadings, dispositive motions, discovery motions, settlement, etc.). Reads the tagged 02/07 case files; writes nothing to the case folder.
argument-hint: '<case> [chron|docket] [issue/witness slugs, docket categories, party, date range, "hot"]'
---

# Case View Command

Build a filtered view of a case's chronology or docket using the `case-view` skill.

$ARGUMENTS

## Steps

1. Read `skills/case-view/SKILL.md` and follow its procedure.
2. Resolve the case from the argument and `_system/case-index.md`.
3. If the argument names a witness or issue, read the Tag Legend in the case's `02-chronology.md` and match to an existing slug. If no slug matches, stop and show the legend — do not guess.
4. If the argument names a docket category, it must be one of: `pleading`, `dispositive`, `class-cert`, `discovery`, `discovery-motion`, `settlement`, `scheduling`, `venue`, `trial`, `appeal`, `admin` (protocols §17.1). Map plain language to these ("MTDs" → `dispositive`; "motions to compel" → `discovery-motion`; "the complaints" → `pleading`).
5. If the source file is untagged, offer to backfill per protocols §17.5 before generating.
6. Run `{plugin root}/skills/case-view/scripts/build_view.py` with the preset, publish the result with the session's artifact tool, and report the match count in one sentence.

## Examples

- `/bartlebot:case-view Prime docket settlement` → docket entries tagged `settlement`, newest first
- `/bartlebot:case-view Acme chron merger-agreement` → chronology rows tagged with that issue
- `/bartlebot:case-view Acme chron @smith` → everything tagged to the witness slug `smith`
- `/bartlebot:case-view Acme docket Court 2026-01-01..` → everything the Court issued since Jan 1, 2026
- `/bartlebot:case-view Prime hot` → HOT chronology entries only
