# Installing the plugins

Each plugin installs natively on Claude, ChatGPT and Microsoft 365 Copilot. On any other tool, use the
paste-in prompt and guide files. `scripts/build.py` makes every package listed here.

## Download links

The latest release has a download for each platform:
https://github.com/Dual-Logic/dual-logic-discovery-plugins/releases/latest

| Download | What is inside |
|---|---|
| `discovery-overview-claude.zip` | The six Discovery Overview skills for Claude |
| `discovery-overview-chatgpt.zip` | The six skills for ChatGPT |
| `discovery-overview-copilot.zip` | The six skills for Microsoft 365 Copilot (SKILL.md at each zip root) |
| `discovery-overview-guides.zip` | The paste-in setup prompt and guide files, for any other AI tool |

Unzip the download once. Upload the six .zip files inside it as they are.

If a download does not work on your platform, contact Dual Logic. We send an export of the plugin you
need for your platform.

We checked this file against vendor documentation in December 2026. Items marked **verify** were new
or not fully documented. Confirm them on the first real install, then update this file.

| | Claude | ChatGPT | Microsoft 365 Copilot |
|---|---|---|---|
| **Org-wide** | Owner provisions the skills (Team/Enterprise) | Admin uploads the plugin zip | Admin uploads the app package |
| **One person** | Plugins › Add › Upload plugin, each skill zip | Skills › Add › Upload, each skill zip | Plugins › Cowork › Add › Upload, each skill zip |
| **Plans** | Any paid plan; Team/Enterprise owner must enable Skills | Business, Enterprise, Edu | Microsoft Copilot (Premium) / Microsoft 365 Copilot license (**verify** naming) |
| **Package** | `claude/<plugin>/<skill>.zip` | `chatgpt/<plugin>-plugin.zip`; single skills in `chatgpt/skills/` | `copilot/<plugin>-app-package.zip`; single skills in `copilot/skills/` |
| **Not packaged** | | AI Integration Roadmap (use the paste-in prompt) | |

## Claude

- **Org-wide (Team or Enterprise):** an owner goes to Admin settings › Capabilities, turns on "Cloud
  code execution and file creation" and Skills, then uploads the skills from the org Plugins page
  ("Manage org plugins") to provision them for everyone.
- **One person:** Settings › Capabilities › turn on "Code execution and file creation" (newer layout:
  "Create and edit files"). Then Plugins › Add › Upload plugin, one skill zip at a time. Older
  accounts still show Customize › Skills › + › Upload a skill.
- **Claude Code or Cowork:** `/plugin install <plugin> --marketplace Dual-Logic/dual-logic-discovery-plugins`
  (the repo is public).

## ChatGPT (Business, Enterprise, Edu)

- **Org-wide:** an admin needs the "Upload plugins" permission. It is off by default on Enterprise, so
  turn it on under Permissions & roles. The admin goes to the admin console › Plugins › Add › Upload
  plugin and uploads `chatgpt/<plugin>-plugin.zip`. New plugins start private: use ••• › Share plugin, or publish it to the
  workspace and set it to Available or Installed. Users find it in the Plugin Directory under "Your
  workspace".
- **One person:** Skills › Add › Upload from your computer, one zip from `chatgpt/skills/` at a time.
  Share it with colleagues from the Plugin Directory › Skills tab › ••• › Share.
- **Package:** skills only, with `.codex-plugin/plugin.json` (ChatGPT's manifest) and
  `.claude-plugin/plugin.json` (kept for OpenAI's Claude-plugin import). No apps or connectors.
- **Verify:** that the workspace upload accepts this layout, that skills-only plugins run on web and
  mobile, that skills run inside Projects (the Discovery Overview runs in a project), and the size
  limits.
- Help pages: help.openai.com articles 20001066 (skills) and 20001256 (plugins);
  developers.openai.com/plugins.

## Microsoft 365 Copilot

- **Org-wide:** in the Microsoft 365 admin center, Agents › Tools › Registry › Upload, then install
  `copilot/<plugin>-app-package.zip`. Under Agents › Settings › Agent and plugin access, allow the
  publisher. Under Agents › Tools › Plugins › [plugin] › Users, choose All users or groups.
- **One person (Cowork, the route the Discovery Overview uses):** Plugins › Cowork tab › Add ›
  Upload, one zip from `copilot/skills/` at a time (each has SKILL.md at the zip root, as Copilot
  requires). Run the discovery in a Cowork project, not a Notebook: notebooks don't run skills.
- **One person (Copilot Chat only):** Agents › More agents › Add › Upload skill. Needs Microsoft
  Copilot (Premium).
- **Package:** a Teams/Microsoft 365 app manifest (v1.31) listing the skills under `agentSkills`, with
  the Dual Logic icons. No declarative agent. The manifest id is fixed per plugin, so uploading a new
  version replaces the old one.
- **Limits we meet:** skill name matches its folder, description under 1,024 characters, up to 20
  skills per package, folders 3 deep or less. Microsoft recommends a SKILL.md under 20,000 characters.
  The roadmap builder is about 20,500, and the build warns about it.
- **Verify:** we assembled the manifest from Microsoft's documentation. We didn't generate it with
  `wiqd plugin create`. Run `wiqd` validation (or a test upload) before the first client install.
  Also verify that uploaded skills run in Cowork project tasks, and whether Cowork's Upload accepts
  the app package as well as single skills.
- Help pages: learn.microsoft.com "Build skills for Copilot Chat", "Deploy a plugin",
  microsoft.github.io/wiqd plugin reference.

## Any other tool

- Discovery Overview: paste `guides/discovery-overview/00-setup-prompt.md` into a new chat. It explains
  the rest.
- Leader interview: paste `guides/leadership-inventory/leader-interview-prompt.txt`.
- Roadmap builder: paste `guides/ai-integration-roadmap/fallback-prompt.md`.
