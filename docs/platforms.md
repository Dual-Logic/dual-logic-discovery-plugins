# Platform guide: Claude, ChatGPT, Gemini, Microsoft 365 Copilot

How the Discovery Overview works on each AI tool: where the project lives, how to add the guides, how
to save each conversation's output, and how to make the summary deck and visual.

We checked this guide against each vendor's help pages in December 2026. The kit assumes a paid
individual or business plan. These tools change often, and your organization's admin settings can turn
features off. If a menu or limit doesn't match what you see, follow what your tool shows and tell Dual
Logic. Items marked **verify** were new or unconfirmed when we wrote this guide.

## How the kit maps onto each platform

| | Claude | ChatGPT | Gemini | Microsoft 365 Copilot |
|---|---|---|---|---|
| **Workspace** | Project (classic: Project coordinator off) | Project | Gemini notebook (personal or Workspace, rolling out); a Gem for Workspace accounts until Gems move to Skills | Cowork project |
| **Conversation guides** | Skills, uploaded on the Plugins page (Team/Enterprise owner must enable Skills) | The Discovery Overview plugin: Plugins › Add › Upload plugin archive (or a workspace admin installs it); fallback: guide files in the project | Guide files in the notebook (or Gem knowledge), called by name | The Discovery Overview skills, uploaded to Cowork on the Plugins page; fallback: guide files in the project |
| **Saving an output** | Download the file, upload it to project files | "Add to project sources" on the response (**verify**); otherwise download and upload | Export to Google Docs, then add the Doc as a Drive source (it stays current) | Cowork saves the output file to OneDrive; it shows under the project's Outputs |
| **Slide deck** | File creation makes a .pptx (needs code execution and file creation on); fallback: an HTML slide artifact | ChatGPT Slides, export to .pptx or Google Slides (**verify**) | Canvas, ask for a presentation; Slides export **unconfirmed**, fallback: Canvas web page | Cowork makes the .pptx with its built-in PowerPoint skill |
| **Operating model visual** | HTML/SVG artifact (renders natively) | Canvas, HTML with preview | Canvas, ask for a web page | An .html file from Cowork, or one PowerPoint slide in the deck |

To install the plugins themselves, see `install.md` (in the Dual Logic kit).

## Claude (claude.ai)

Claude renamed **Customize** to **Plugins** in late 2026. Older accounts may still show Customize.

- **Turn on file creation.** Settings › Capabilities › **Code execution and file creation** (newer
  layouts call it "Create and edit files"). Team and Enterprise: an owner turns on **Cloud code
  execution and file creation** in Admin settings › Capabilities, and turns on **Skills**. Skills
  need this setting.
- **Install the plugin.** Sidebar › **Plugins** › **Add** › **Upload plugin**, and pick the plugin
  file. It installs all the skills at once; they show under "Your plugins". If the upload is
  refused, upload the single skill zips the same way. Older layout:
  Customize › Skills › + › Upload a skill. Skills belong to the account, not the project, so start
  each conversation inside the project and call the skill there.
- **Create the project.** Sidebar › Projects › **New project**. Type the name. Turn **Project
  coordinator** (Beta) off: the discovery uses a classic project, which you can share and which has
  "Set project instructions". Then click **Create project**, click **Set project instructions**,
  paste, and click **Save instructions**. Add files with **+** in the project knowledge area. Files:
  30 MB each, and up to 20 per chat.
- **No skills?** Upload the guide files to the project instead. The project instructions point to them
  by name.
- **Save outputs.** Download the output (or copy it into a .md file) and upload it to the project files.
- **Share with colleagues.** Team and Enterprise: share the project from its menu ("Share project").
  Each colleague also needs the skills, unless an owner provisioned them for everyone.
- **Deck.** Ask for a .pptx (file creation). If file creation is off, ask for an HTML slide artifact
  and use its export option if shown.
- **Visual.** HTML or SVG artifact.
- Help pages: support.claude.com articles 17740565 (one Plugins page), 12512180 (skills), 9519177
  (projects), 9517075 (what projects are), 12111783 (files), 13837440 (plugins).

## ChatGPT

- **Create the project.** Sidebar › New project. Add instructions (project settings) and files. Files
  per project: 25 on Plus, 40 on Pro, Business and Enterprise. Choose project-only memory when asked.
- **Install the plugin.** Plugins › Add › **Upload plugin archive**, and pick the plugin file. It
  installs all the skills at once.
- **No plugin?** Upload the guide files as project files. You can't use a custom GPT inside a project,
  so don't build one.
- **Share with colleagues.** Business and Enterprise: share the project from its menu (shared projects
  use project-only memory) (**verify**).
- **Save outputs.** Use "Add to project sources" on the response if it shows (**verify**). Otherwise,
  download the output and upload it to the project.
- **Deck.** Ask ChatGPT to make slides, then export them to PowerPoint or Google Slides (**verify**,
  released Dec 2026). Fallback: ask Canvas for an HTML slide page.
- **Visual.** Ask Canvas for an HTML page with the diagram and use the preview.
- Help pages: help.openai.com articles 10169521 (projects), 20001066 (skills), 20001605 (slides).

## Google Gemini

- **Create the workspace.** Use a Gemini notebook if the account has notebooks (gemini.google.com ›
  Notebooks › New notebook): add the guide files as sources and paste the instructions. Workspace
  accounts without notebooks: Explore Gems › New Gem, paste the instructions, add files (use "Add from
  Drive" so the files stay current).
- **Gems change (verify):** for personal accounts, Gems move to Skills and Google removes them on
  2026-12-17. Workspace accounts move in 2027. Use a notebook where you can.
- **Admin settings:** "Allow access to Workspace apps" and conversation history must be on for Drive
  sources and notebooks.
- **Save outputs.** Export the response to Google Docs, then add that Doc as a source.
- **Deck.** Canvas › ask for a presentation. Export to Google Slides is **unconfirmed**. Fallback: ask
  for a Canvas web page with one section per slide, then build slides from it.
- **Visual.** Canvas › ask for a web page with the diagram.
- Help pages: support.google.com/gemini answers 16972047 (notebooks), 15146780 (Gems), 18560919
  (Gems to Skills), 16047321 (Canvas).

## Microsoft 365 Copilot

The discovery runs in **Copilot Cowork**, inside a Cowork **project**. Don't use a Copilot Notebook:
notebooks don't run skills. Cowork needs a Microsoft 365 Copilot license. Cowork use is billed by
usage, and an admin can turn it off or set limits, so check with IT first. Microsoft renamed
Cowork's **Customize** page to **Plugins** in November 2026.

- **Install the plugin.** Sidebar › **Plugins** › **Cowork** tab › **Add** › **Upload**, and pick the
  Cowork plugin file. Cowork converts the Claude-format package and installs all the skills. If the
  upload is refused, upload the single skill zips (each has SKILL.md at its root, up to 10 MB). Cowork does not check uploaded skills.
  An admin can also install the app package for everyone (see `install.md`).
- **Create the project.** Sidebar › **Projects** › **+** (or "Add project"). Type the name, pick a
  color, click **Create**. Then open the project › **More actions** (•••) › **Edit instructions**,
  paste, and click **Save**. Project instructions take priority over your general Cowork
  instructions. Add the organization profile and other files to the project context.
- **Run the conversations.** Start each one as a new task inside the project, in Cowork (not Chat).
- **Save outputs.** Ask Cowork to save each output as a file named as the guide says (for example
  `01-direction.md`). Cowork saves files to OneDrive, and they show under the project's **Outputs**.
- **Share with colleagues.** Cowork projects are private to the person who made them. Each colleague
  runs their conversation in their own project and sends the output file to the coordinator.
- **Deck.** Cowork makes the .pptx itself with its built-in PowerPoint skill, saved to OneDrive.
- **Visual.** Ask Cowork for the filled template as an .html file, or one PowerPoint slide in the deck.
- Help pages: learn.microsoft.com "Customize Copilot Cowork" (cowork-customize), "Use projects in
  Copilot Cowork and Chat" (cowork-projects), "Copilot Cowork FAQ", "What's new in Copilot Cowork".

## Open items to verify

- ChatGPT Skills and Slides articles; Gemini Gems-to-Skills page (all dated Dec 2026).
- Gemini Gem file limit (widely cited as 10).
- Copilot Cowork: the label for adding files to a project, and whether uploaded skills run in
  project tasks (Microsoft's pages don't say; test on first install).
- Claude: whether Project coordinator projects run uploaded skills (we use a classic project).
- Gemini Canvas export to Google Slides.
- Whether ChatGPT and Copilot render Mermaid inline.
