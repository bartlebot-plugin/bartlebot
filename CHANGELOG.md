# Changelog

Entries name no firm, person, client, or case. The maintaining firm keeps the detailed build history separately.

## v1.0.5 — 2026-11-05

- README opens with the BartleBot banner (`BartleBot-banner.png`, now in the repository root).

## v1.0.4 — 2026-11-05

- The repository now serves as a plugin marketplace (`.claude-plugin/marketplace.json`, plugin at the repository root). README: install from the repository, and how updates arrive.

## v1.0.3 — 2026-11-05

- General litigation wording: protocols template §7 applies when a case is pleaded as a class action; case-analysis takes the firm's posture (plaintiff or defendant, individual or class) from the master summary and asks if it is missing; the project `CLAUDE.md` that setup writes begins "You are assisting a litigation attorney."

## v1.0.2 — 2026-11-05

- README, GETTING-STARTED, and the plugin description now describe BartleBot as built for litigation attorneys and paralegals.

## v1.0.1 — 2026-11-05

- New `README.md` for the repository.
- GETTING-STARTED reorganized for new firms: companion software (required, recommended, optional), installing from a file or a GitHub marketplace, adding connectors and setting tool permissions, setting the plugin up for the firm (firm information, Word templates, calendar and task IDs, house style, scheduled tasks), and opening the first case. The billing section is now generic.

## v1.0.0 — 2026-11-05 (internal release)

BartleBot replaces the `legal` plugin (last version 4.30.0). Uninstall `legal` before installing BartleBot. The Claude Cases folder, firm settings, and templates carry over unchanged.

- **Name.** Plugin `bartlebot`; commands are `/bartlebot:<command>` (the prefix may be dropped when no other plugin uses the name). Command and skill names are unchanged.
- **Team mode** (`team.mode: team` in `_system/firm-settings.md`; solo mode is unchanged and remains the default):
  - Per-user profiles in `_system/users/<Initials>.md`: cases followed and the role on each (manager, backup, subscriber), firm-wide manager, away dates, run cadence, email settings. Generated `_system/case-roster.md`.
  - One writer per shared file. Non-managers' changes go to suggestion queues (`<case>/_queue/`, `_system/_queue/` for firm-wide files); calendar and task writes by anyone after a duplicate check, with a notice to the manager.
  - Chat intake with SHA-256 claim markers in `_system/intake-seen/`; the shared `_inbox/` is handled only by the firm-wide manager.
  - New command `manage-cases`: applies routine suggestions, flags judgment items, verifies notices, reports stale items, double claims, sync conflicts, and failed scheduled runs; flagged-item review in a live session.
  - Backup coverage while a manager is away; 48-hour report to the backup; takeover only by agreement.
  - New skill `team-mode` (rules and `scripts/team.py`); team-mode checks in every skill that writes case files, the calendar, or tasks; `status-briefing` defaults to followed cases; `learn` queues firm-wide changes; `case-dashboard` is refreshed by its owner.
- **Setup:** first-user solo or team choice; join mode; edit mode (own cases, roles, away dates); switching a solo firm to team mode; optional scheduled tasks (daily brief, time write-up, manager run, dashboard refresh). Copies `team.py` and `fill_firm_templates.py` to `_system/scripts/`.
- **New skill `daily-brief`:** a chat brief for followed cases — today's events, deadlines in the next seven days, tasks due, and emails needing action. Writes nothing.
- Protocols template §21 (team mode); firm-settings template `team:` block; GETTING-STARTED §3A; help updated.

## Before BartleBot

Released as `legal`. Its last versions (4.29.0–4.30.0) added the firm settings layer (every firm-specific fact read from `_system/firm-settings.md`, generic Word templates filled by setup, class, individual contingent, and hourly fee agreements), the `discovery-meet-and-confer-letter` command, consistent command and skill names, and the help skill. Earlier versions were developed for a single firm; their history is not distributed.
