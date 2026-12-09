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
| **Workspace** | Project | Project | Gemini notebook (personal or Workspace, rolling out); a Gem for Workspace accounts until Gems move to Skills | Copilot Notebook |
| **Conversation guides** | Skills, run by name (Team/Enterprise owner must enable) | The Discovery Overview plugin, installed by a workspace admin (Business/Enterprise/Edu), or skill uploads; fallback: guide files in the project | Guide files in the notebook (or Gem knowledge), called by name | The Discovery Overview skills, installed by an admin as a plugin or uploaded by the user; fallback: guide files as notebook references |
| **Saving an output** | Download the file, upload it to project files | "Add to project sources" on the response (**verify**); otherwise download and upload | Export to Google Docs, then add the Doc as a Drive source (it stays current) | "Save to Pages" or "Edit in Pages", then add the Page to the notebook |
| **Slide deck** | File creation makes a .pptx (needs code execution and file creation on); fallback: an HTML slide artifact | ChatGPT Slides, export to .pptx or Google Slides (**verify**) | Canvas, ask for a presentation; Slides export **unconfirmed**, fallback: Canvas web page | Save the summary as a Word file, then Copilot in PowerPoint: "Create a presentation from file" (Microsoft 365 Copilot license) |
| **Operating model visual** | HTML/SVG artifact (renders natively) | Canvas, HTML with preview | Canvas, ask for a web page | A PowerPoint slide (SmartArt or shapes) built by Copilot in PowerPoint, or Mermaid source pasted into a Mermaid editor |

To install the plugins themselves, see `install.md` (in the Dual Logic kit).

## Claude (claude.ai)

- **Create the project.** Sidebar › Projects › Create project. Name it, then "Set project instructions"
  and add files. Files: 30 MB each, and up to 20 per chat.
- **Install the skills.** Settings › Capabilities: turn on "Code execution and file creation". Then
  Customize › Skills › + › Upload a skill, one zip at a time. Skills belong to the account, not the
  project, so start each conversation inside the project and call the skill there. On Team and
  Enterprise an owner must turn on Skills (Organization settings › Plugins & skills) and can provision
  them for everyone.
- **No skills?** Upload the guide files to the project instead. The project instructions point to them
  by name.
- **Save outputs.** Download the output (or copy it into a .md file) and upload it to the project files.
- **Share with colleagues.** Team and Enterprise: share the project from its menu. Each colleague also
  needs the skills, unless an owner provisioned them for everyone.
- **Deck.** Ask for a .pptx (file creation). If file creation is off, ask for an HTML slide artifact
  and use its export option if shown.
- **Visual.** HTML or SVG artifact.
- Help pages: support.claude.com articles 9519177 (projects), 12512180 (skills), 12512198 (custom
  skills), 13119606 (org skills), 12111783 (files).

## ChatGPT

- **Create the project.** Sidebar › New project. Add instructions (project settings) and files. Files
  per project: 25 on Plus, 40 on Pro, Business and Enterprise. Choose project-only memory when asked.
- **Guides.** Upload the guide files as project files. You can't use a custom GPT inside a project, so
  don't build one.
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

- **Create the notebook.** Copilot app › Notebooks › New notebook › Add Copilot instructions, then add
  references (the guide files in OneDrive or SharePoint). Needs a Microsoft 365 Copilot license and
  OneDrive.
- **Guides.** Add them as notebook references. The notebook instructions call them by name. (You can
  build an Agent Builder agent, with 8,000-character instructions, but you can't use it inside a
  notebook. Don't use one for this kit.)
- **Save outputs.** On the response, "Save to Pages" (or "Edit in Pages"), title the Page with the
  file name without ".md" (for example "01-direction"). Then add the Page to the notebook if Copilot
  doesn't add it automatically.
- **Share with colleagues.** Share the notebook if the option shows (**verify**). Otherwise each
  colleague runs their conversation in their own notebook and sends the Page to the coordinator.
- **Check the instructions.** After you paste them, check that they still end with the SUMMARY
  section. Microsoft doesn't publish the notebook instruction limit.
- **Deck.** Ask Copilot to write the summary as a Word document and save it to OneDrive. In
  PowerPoint, Copilot › "Create a presentation from file" and pick it. Needs the Microsoft 365
  Copilot license.
- **Visual.** In the same deck, ask Copilot in PowerPoint for one slide that shows the operating model
  as stages with teams and systems underneath. Or paste the Mermaid source from the summary into a
  Mermaid editor and insert the picture.
- Help pages: support.microsoft.com "Copilot Notebooks licensing" and "Add reference files to your
  Microsoft 365 Copilot notebooks"; learn.microsoft.com "Agent Builder".

## Open items to verify

- ChatGPT Skills and Slides articles; Gemini Gems-to-Skills page (all dated Dec 2026).
- Gemini Gem file limit (widely cited as 10).
- Copilot Notebook reference limits (Microsoft pages disagree: 50 / 100 / 300).
- Gemini Canvas export to Google Slides.
- Whether ChatGPT and Copilot render Mermaid inline.
