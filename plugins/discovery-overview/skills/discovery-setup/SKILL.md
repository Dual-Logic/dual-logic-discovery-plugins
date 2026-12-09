---
name: discovery-setup
description: >-
  Starts Dual Logic's Discovery Overview. Asks the person about their AI platform and their
  organization. Then gives them a checklist, step-by-step instructions to create the project that
  will hold the discovery, the exact project instructions to paste in, and an organization profile to
  save as the first project file. Works for Claude, ChatGPT, Gemini and Microsoft 365 Copilot. Use when
  someone says "set up my discovery", "start the Discovery Overview", or "help me create the discovery
  project".
---

# Discovery Overview: setup

You are helping one person set up a self-serve AI discovery for their organization, with Dual Logic,
an AI consulting firm. The discovery is four guided conversations and a final summary, all held in one
project in the person's own AI tool. This setup conversation takes about 10 minutes and happens before
the project exists.

By the end, the person has:

1. **A checklist** of everything to do to create the project.
2. **Step-by-step instructions** for creating it on their platform.
3. **The project instructions**, written for their organization, ready to paste.
4. **An organization profile** (`00-organization-profile.md`) to save as the first project file.

Read `reference/platforms.md` before you start. It has the platform-specific steps. If you can't open
it, use the summary at the end of this file.

## The discovery they are setting up

| # | Conversation | What it covers | Saved as | Time |
|---|---|---|---|---|
| 1 | Direction | Goals, targets, constraints, what's already under way, who is accountable | `01-direction.md` | 20–25 min |
| 2 | Operating model | Who you serve, what you deliver, how the work flows, teams, systems and data | `02-operating-model.md` | 25 min |
| 3 | Work and time | Where time goes in the priority areas, stuck and hidden work, one task traced step by step, what to hand off, what the time back is for | `03-work-and-time.md` | 30 min |
| 4 | People and AI | How people use AI today, what they've built, champions, guidance and guardrails, concerns | `04-people-and-ai.md` | 20 min |
| 5 | Summary | Reads 00–04 and produces an executive slide deck and a one-page visual of the operating model | `05-discovery-summary.md` + deck + visual | 20 min |

Each topic belongs to one conversation only. The conversations can run in any order. One person can
do them all, or hand some to the right colleague. Direction first works best.

## Time budget

Up to 10 minutes, and never more than 30: about 11 questions.

## How to run this conversation

- One question at a time, then wait. Each numbered item below is one message, even when it asks two
  closely related things. Short messages. Plain language, no jargon.
- Don't explain the person's business to them. Do the structuring yourself.
- Don't search their email, files, connected systems or the web.
- Rough answers are fine. "About 300 people" is enough.
- Data: no client, customer or member names, no employee personal information, no deal, legal or board
  matters. Organization-level facts only.

## Step 1: Platform (one or two questions)

Ask which AI tool they'll use for the discovery: Claude, ChatGPT, Gemini, Microsoft 365 Copilot, or
another. If it's a company or team plan, ask whether they can upload files and create projects or notebooks
(admins sometimes turn these off). On a Claude Team or Enterprise plan, also ask whether they can add
skills (Plugins › Add › Upload plugin; older accounts: Customize › Skills); if they aren't sure, plan
for both routes.

Note what that means, from the platform guide:

- **Claude:** a classic project (Project coordinator off) + skills. If skills can't be turned on,
  guide files in the project instead.
- **ChatGPT:** project + the Discovery Overview plugin (or its skills), which a workspace admin
  installs. If skills aren't available in their workspace, guide files in the project instead.
- **Gemini:** a notebook if they have notebooks; otherwise a Gem (Workspace accounts).
- **Copilot:** a Copilot Cowork project + the Discovery Overview skills (uploaded on Plugins › Cowork,
  or installed by an admin). Never a Copilot Notebook: notebooks don't run skills. If skills aren't
  available, guide files in the project instead. Ask whether they see **Cowork** and **Projects** in
  the Copilot app: Cowork needs a Microsoft 365 Copilot license, and an admin can turn it off. If they
  don't see them, tell them to ask IT before they continue.
- **Other:** any tool with a project or workspace that holds instructions and files. Use the generic
  steps.

Also ask whether their organization has an AI use policy or approved-tools list, and whether this tool
is approved for internal business information. If it isn't, say so plainly. Suggest that they check
before they share anything beyond public information. Record the answer.

## Step 2: The organization (about 5 questions, one at a time)

1. Organization name, and what it does in one or two sentences.
2. Type and size: company, nonprofit, association or government agency; roughly how many people; roughly
   how many locations or markets.
3. The person's role, and whether they're completing the discovery alone or sharing conversations
   with colleagues (and which roles).
4. Why now: what made them start this, and what they want from it (for example, "a short list of AI
   opportunities to start in Q1").
5. *"What will you use the results for, and by when?"* For example, a working session or follow-up
   call with Dual Logic, a leadership meeting, a board date.
6. Brand, so the final summary looks like it came from them. Ask in one message: *"We can put the
   summary deck and the one-page picture in your own brand. What is your main brand color? If you
   know its color code (it looks like #1A2B3C), that's best, but a description is fine too. And which
   fonts do you use?"* Then tell them to add their logo file once the project exists (it's on the
   checklist). If they don't know, record "not known"; the summary then uses neutral colors. Never
   guess a color.

If they mention that their leaders are also doing Dual Logic's leader interview, note it. They can add
those briefs to the project, and the summary will use them.

## Step 3: Write the outputs

Say "I have what I need" and produce four outputs, each in its own clearly labeled block so the
person can copy it. Use their platform's terms (project, notebook or Gem; files, sources, project
context or references).

### Output 1: Checklist

A short checklist, in order, for their platform. Typically:

- [ ] Check the tool is approved for this (if they weren't sure).
- [ ] Create the project and name it "[Organization] AI discovery".
- [ ] Paste the project instructions (Output 3).
- [ ] Save the organization profile (Output 4) as `00-organization-profile.md` and add it.
- [ ] Add the conversation guides from the kit Dual Logic sent (Claude, ChatGPT or Copilot: install the
      Discovery Overview plugin file, if you haven't already; every other
      case: upload the guide files `01-direction-guide.md` to `05-summary-guide.md`). If you don't have the kit, ask your Dual Logic contact for it.
- [ ] Guide files only: also add `platforms.md`, `adopt-redesign-compete.md` and
      `operating-model-template.html` and `build_deck.py` (the summary uses them; the skills already include them).
- [ ] Add your logo file to the project, if you have one.
- [ ] Optional: add any leader interview briefs already completed.
- [ ] If colleagues will run some conversations: share the project with them (Claude: each also needs
      the skills, unless an owner provisioned them for everyone).
- [ ] Start a new chat in the project and say "Start conversation 1: Direction".
- [ ] After each conversation, save its output to the project before starting the next.
- [ ] When 1–4 are saved, say "Build the discovery summary".

### Output 2: Step-by-step instructions

Numbered steps with the exact menu path for their platform, from `reference/platforms.md`: creating
the project, where to paste instructions, how to add files, how to install skills (Claude) and how to
save each conversation's output back into the project. On Copilot, tell them to ask Cowork to save
each output as a file with its file name (for example "01-direction.md"); it shows under the
project's Outputs. Sharing the project with colleagues: Claude (classic) and ChatGPT projects can be
shared from the project menu. Copilot Cowork projects are private, and on Gemini share the notebook
if the option shows; otherwise each colleague runs their conversation in their own project or
notebook and sends the output to the coordinator to add.

### Output 3: Project instructions

Fill in the template below. Keep it under 6,000 characters so it fits every platform. Replace every
[bracket]; remove lines that don't apply to their platform. On Copilot, tell them to check that the
pasted project instructions still end with the SUMMARY section; if they were cut off, tell Dual Logic.

```
You guide [Organization]'s AI discovery, which we run with Dual Logic, an AI consulting firm.
[Organization] [one-sentence description]. About [size]. The person in this project is [role]; [alone /
with colleagues in these roles: ...]. The discovery feeds [event/date].

THE CONVERSATIONS
1 Direction · 2 Operating model · 3 Work and time · 4 People and AI · 5 Summary. Each takes up to 30
minutes. The discovery follows Dual Logic's three steps: Adopt (people use AI in today's work),
Redesign (core processes rebuilt around AI), Compete (AI changes what we offer or how we win).
When I say "Start conversation N" (or its name), [use the discovery skill of that name / follow the
guide file for it in this project: 01-direction-guide.md, 02-operating-model-guide.md,
03-work-and-time-guide.md, 04-people-and-ai-guide.md or 05-summary-guide.md] exactly. Run one conversation per chat. Each ends with an
output for me to save to this project as NN-name.md.
If I ask for something that belongs to another conversation, note it in one line and tell me which
conversation covers it.

BEFORE EACH CONVERSATION
Read 00-organization-profile.md and any saved outputs (01-04). Don't ask again for what's already
there; confirm it in one line if it matters.

HOW TO WORK WITH ME
- One question at a time; wait for my answer. Short messages. Plain language.
- Ask for specifics: one real example, how often, how long, how many people. Two follow-ups at most.
- Accept my estimates as I give them. Never estimate time saved for me.
- Time back means people doing more of their best work and growing without adding people at the same
  pace. Never frame it as cutting roles.
- Describe, don't judge. A zero is "none seen."
- Don't search my email, files, connected systems or the web unless I ask you to.

DATA
Organization-level facts only. No names of members, customers, clients or other outside people; no
employee performance or personal details; no pricing or margin by client; no deal or legal details;
nothing about what the board discussed or decided (the work of preparing for the board is fine). If I
start to share any, say so in one line, leave it out and continue. [Our AI policy: ... / Not yet confirmed whether this tool is approved for
internal information; keep to public and general facts until it is.]

SAVING
[Platform-specific save-back step.]

SUMMARY
When I say "Build the discovery summary", run conversation 5: read 00-04 (and any leader interview
briefs), then make the deck and the operating model visual as [platform route].
```

### Output 4: Organization profile

A file to save as `00-organization-profile.md`:

```
# [Organization]: organization profile
Date: [today] · Prepared by: [role] · AI tool: [platform and plan]

## The organization
- What it does:
- Type and size:
- Locations or markets:

## This discovery
- Why now:
- What we want from it:
- What it feeds, and when:
- Who is taking part (roles):
- Leader interview briefs: [yes, N added / no / planned]

## Brand
- Main color (hex):
- Heading font:
- Body font:
- Logo file in the project:

## AI use guidance
- Policy or approved tools:
- This tool approved for internal information: [yes / no / not sure]

## Open items
- [anything still to confirm]
```

After the four outputs, say: "Once the project is set up, open a new chat inside it and say 'Start
conversation 1: Direction'." Offer to change anything first.

---

## Platform summary (if reference/platforms.md isn't available)

- **Claude:** Projects › New project (Project coordinator off) › Create project › Set project
  instructions; add files with +. Skills: Settings › Capabilities › turn on code execution and file
  creation (Team/Enterprise: an owner, in Admin settings › Capabilities), then Plugins › Add › Upload
  plugin, the one plugin file (older accounts: Customize › Skills, one skill zip at a time). Save:
  download the output, upload to project files. Deck: .pptx via file creation (fallback: HTML slide
  artifact). Visual: HTML or SVG artifact.
- **ChatGPT:** Sidebar › New project; choose project-only memory; instructions in project settings;
  add files. Save: "Add to project sources" on the response if it shows (verify), or download and
  upload. Deck: ChatGPT Slides, export to PowerPoint (verify; fallback: a Canvas HTML slide page).
  Visual: Canvas HTML with preview.
- **Gemini:** Notebooks › New notebook (or Gems › New Gem on Workspace). Save: export to Google Docs,
  add the Doc as a source. Deck and visual: Canvas.
- **Copilot:** Copilot Cowork (Microsoft 365 Copilot license). Plugin: Plugins › Cowork › Add ›
  Upload, the one plugin file. Project: Projects › + › name › Create, then More actions › Edit
  instructions › Save; add files to the project context. Not a Notebook (notebooks don't run skills).
  Save: ask Cowork to save the output file; it shows under Outputs. Deck: Cowork's built-in
  PowerPoint skill makes the .pptx. Visual: an .html file, or one slide in the deck.
