# Changelog

Entries name no firm, person, client, or case. The maintaining firm keeps the detailed build history separately.

## v1.1.0 — 2026-11-05

- **Private inboxes (team mode).** Each user drops documents into their own `BartleBot Inbox`, a folder outside the shared BartleBot folder that only they can see (`inbox_folder` in the profile), or attaches them in chat. `process-inbox` handles only the signed-in user's inbox and attachments, claims each document with the duplicate marker, and moves originals to that inbox's `_processed/`. The shared `_inbox/` is not used in team mode.
- Setup Step 13 creates the private inbox, connects it in Cowork, and walks the user through a **Send to > BartleBot Inbox** shortcut and a Quick Access pin. Team-mode skill, protocols template §21, GETTING-STARTED, and help updated.

## v1.0.9 — 2026-11-05

- The case-system folder can have any name. Setup suggests `BartleBot`, accepts another name or keeps an existing folder's name, and records it in `vault.name` in firm settings. Instructions and guides call it "the BartleBot folder"; script placeholders are `<BartleBot folder>`; the case dashboard reads the name for its footer and Obsidian links (new `{{VAULT_NAME}}` token).

## v1.0.8 — 2026-11-05

- README install section rewritten for collaborators: the repository address and owner, access and GitHub connection steps, installing, keeping up to date with Sync automatically or Check for updates, and fixes for the two errors. Repository-maintenance notes and file-install steps removed.

## v1.0.7 — 2026-11-05

- README: what installing from the private repository needs (repository access, GitHub connected to Claude, the Claude GitHub App allowed on the repository); fixes for the two errors seen when adding the marketplace; a "Maintaining this repository" section on where the manifests go and on version numbers.

## v1.0.6 — 2026-11-05

- README: install steps name this repository (`bartlebot-plugin/bartlebot`).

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
- GETTING-STARTED reorganized for new firms: companion software (required, recommended, optional), installing from a file or a GitHub marketplace, adding connectors and setting tool permissions, setting the plugin up for the firm (firm information, Word templates, calendar and task IDs, house style, scheduled tasks), and opening the first case. 
