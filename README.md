![BartleBot: For the work you would prefer not to do.](BartleBot-banner.png)

# BartleBot

*For the work you would prefer not to do.*

BartleBot is a plugin for Claude Cowork, built for litigation attorneys and paralegals. It keeps a structured case file system in a shared folder and adds commands and skills that do the following:

- draft briefs (outline first, then section by section, with attorney approval at each step);
- research and summarize authorities;
- draft and answer written discovery and meet-and-confer letters;
- prepare deposition outlines, hearing notebooks, and trial notebooks;
- file incoming documents and keep the case files, calendar, and task list current;
- produce Word documents on the firm's own templates, with automatic tables of authorities;
- write client updates, status briefings, a daily brief, and draft time entries.

It works for one lawyer (**solo mode**) or for several lawyers who share one case folder (**team mode**). In team mode each case has one manager, who writes its case files. Everyone else's changes wait in a queue for the manager to apply.

## Install

**From this repository (recommended; updates come from here):**

1. In the Claude desktop app, open **Customize > Plugins** and select **Add marketplace**.
2. Enter `{owner}/{repo}` (this repository).
3. Install **BartleBot** from that marketplace. To get a new version later, select **Check for updates** on the marketplace, or turn on **Sync automatically**.

**From a file:** download the newest `bartlebot-vX.Y.Z.plugin`, open **Customize > Plugins**, choose the upload option, and select the file.

Then follow **[GETTING-STARTED.md](GETTING-STARTED.md)**. It covers the software you need, how to connect your calendar, task, and email apps, and how to set the plugin up for your firm with `/bartlebot:setup`.

Commands are typed `/bartlebot:<command>`, or just `/<command>` when no other plugin uses the same name. Skills start on their own when a request matches ("convert this to Word," "summarize these opinions").

**Updating:** remove the old version under **Customize > Plugins** before installing the new one. **Coming from the `legal` plugin?** Remove `legal` first. Your Claude Cases folder, firm settings, and templates carry over.

## What's in the repository

| Path | Contents |
|---|---|
| `commands/` | Slash commands (`setup`, `open-case`, `process-inbox`, `draft-brief`, `manage-cases`, …) |
| `skills/` | Skills, each with its `SKILL.md`, references, and scripts |
| `references/` | Case file templates, generic Word templates, the protocols and firm-settings templates, brief-writing references |
| `GETTING-STARTED.md` | Setup and user guide, with the full command and skill catalogs |
| `CHANGELOG.md` | Version history |
| `.claude-plugin/` | `plugin.json` (the plugin's name, version, and description) and `marketplace.json` (lets this repository serve as a plugin marketplace) |

Firm-specific information (names, addresses, bar numbers, calendars, billing) is not stored in the plugin. Setup writes it into the firm's own `Claude Cases/_system/firm-settings.md`, and fills the firm's copies of the Word templates from that file.

## Help

Ask Claude in your Claude Cases folder: "how do I …," "what can you do," "is there a command for …." The help skill answers from the plugin's own documentation. To suggest an improvement, describe it and run `/bartlebot:learn` at the end of the session.

## Author

Amy E. Tabor
