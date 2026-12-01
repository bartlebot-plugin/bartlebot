![BartleBot: For the work you would prefer not to do.](BartleBot-banner.png)

# BartleBot™

*For the work you would prefer not to do.*

Website: https://bartlebot.com

BartleBot is a plugin for Claude Cowork, built for litigation attorneys and paralegals. It keeps a structured case file system in a shared folder and adds commands and skills that do the following:

- draft briefs (outline first, then section by section, with attorney approval at each step);
- research and summarize authorities;
- draft and answer written discovery and meet-and-confer letters;
- prepare deposition outlines, hearing notebooks, and trial notebooks;
- file incoming documents and keep the case files, calendar, and task list current;
- produce Word documents on the firm's own templates, proofread and cite checked;
- write client updates, status briefings, a daily brief, and draft time entries.

It works for one lawyer (**solo mode**) or for several lawyers who share one case folder (**team mode**). In team mode each case has one manager, who writes its case files. Everyone else's changes wait in a queue for the manager to apply.

## Install

BartleBot is installed from this repository, https://github.com/bartlebot-plugin/bartlebot, which is private. The repository owner is Amy E. Tabor.

**Before you start**

1. **Get access to the repository.** Ask Amy E. Tabor to add your GitHub account as a collaborator, then accept the invitation GitHub emails you. Sign in to GitHub and open https://github.com/bartlebot-plugin/bartlebot to confirm you can see it.
2. **Connect GitHub to Claude.** In Claude, select **Plugins** in the sidebar, open the **Connectors** tab, select **GitHub**, and click **Connect**. Sign in to GitHub when asked.
3. **If GitHub shows the Claude app's installation page,** choose **bartlebot-plugin** and select **Request** access to the **bartlebot** repository. Amy E. Tabor approves the request.

**Install**

1. In Claude, select **Plugins** in the sidebar, then **Add**, then **Add marketplace**.
2. Enter `bartlebot-plugin/bartlebot`.
3. Install **BartleBot** from that marketplace.
4. Follow **[GETTING-STARTED.md](GETTING-STARTED.md)**. It covers the software you need, how to connect your calendar, task, and email apps, and how to set the plugin up for your firm with `/bartlebot:setup`.

**Keep it up to date**

On the **Plugins** page, open the **bartlebot-plugin/bartlebot** marketplace and turn on **Sync automatically**, so new versions arrive on their own. Or select **Check for updates** whenever you want the latest version.

**If adding the marketplace fails**

| Message | Fix |
|---|---|
| "Repository not accessible. If it's private, the Claude GitHub App needs access to this repository." | Finish the three steps under "Before you start." Your GitHub account must be able to see the repository, and the Claude GitHub App must have access to it. |
| "This repository isn't a marketplace — no manifest found at .claude-plugin/marketplace.json." | Tell Amy E. Tabor; the repository needs a fix. |

**Using it**

Commands are typed `/bartlebot:<command>`, or just `/<command>` when no other plugin uses the same name. Skills start on their own when a request matches ("convert this to Word," "summarize these opinions").

## What's in the repository

| Path | Contents |
|---|---|
| `skills/` | Every command and skill, one folder each, with its `SKILL.md`, references, and scripts. Commands (`setup`, `open-case`, `process-inbox`, `draft-brief`, `manage-cases`, …) are skills typed with a slash |
| `references/` | Case file templates, generic Word templates, the protocols and firm-settings templates, brief-writing references |
| `GETTING-STARTED.md` | Setup and user guide, with the full command and skill catalogs |
| `CHANGELOG.md` | Version history |
| `.claude-plugin/` | `plugin.json` (the plugin's name, version, and description) and `marketplace.json` (lets this repository serve as a plugin marketplace) |

Firm-specific information (names, addresses, bar numbers, calendars, billing) is not stored in the plugin. Setup writes it into the firm's own `_system/firm-settings.md`, and fills the firm's copies of the Word templates from that file.

## Help

Ask Claude in your BartleBot folder: "how do I …," "what can you do," "is there a command for …." The help skill answers from the plugin's own documentation. To suggest an improvement, describe it and run `/bartlebot:learn` at the end of the session; where the plugin itself would have to change, Claude offers to draft an email to hello@bartlebot.com for you to send.

## Author

Amy E. Tabor

BartleBot™ is a trademark of Amy E. Tabor. © 2026 Amy E. Tabor.
