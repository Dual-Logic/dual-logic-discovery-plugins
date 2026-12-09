# Simulated run: discovery-setup (Claude Team, GLAFM)

**How it ran:** simulated, 2026-12-09. The facilitator followed
`plugins/discovery-overview/skills/discovery-setup/SKILL.md` exactly, with `docs/platforms.md` as
`reference/platforms.md` (the build script copies it there). The user answered only from
`/tmp/glafm-test/persona-facts.md` plus the brand answers given for this test. No web or MCP tools.

Minute estimate: 1 per question and answer, 2 for a long answer. Running total in brackets.

---

**User:** Hi. Dual Logic said to start here. Set up my discovery?

**Facilitator Q1:** Happy to. This takes about 10 minutes, and at the end you'll have everything you
need to create the project that holds your discovery. First: which AI tool will you use for it? Claude,
ChatGPT, Gemini, Microsoft 365 Copilot, or something else?

**User:** Claude. We're on the Team plan. I'm in it most days, honestly.

*[1 min]*

**Facilitator Q2:** Good. On a Team plan, admins sometimes switch features off. Can you upload files
and create projects in your Claude?

**User:** Yes to both. I built a project for our AMS upgrade notes a few weeks ago, so projects work.

*[2 min]*

*[Simulation note: the skill asks only about files and projects. It never asks whether Skills are
turned on for the Team organization, which an owner must enable. The facilitator can't tell whether to
use skills or guide files, so Outputs 1 to 3 below carry both routes.]*

**Facilitator Q3:** Does your organization have an AI use policy or an approved-tools list? And is
Claude approved for internal business information?

**User:** We do. We adopted AI guidelines in the spring. Claude's approved, that's the official tool.
The big rules are that member personal data and anything from the board stays out. Our IT manager
approves any new tool. People mostly know the rules. Mostly.

*[4 min, long answer]*

**Facilitator Q4:** Thanks, that helps. Now your organization. What's its name, and what does it do,
in a sentence or two?

**User:** Great Lakes Association of Facility Managers, GLAFM. We're the professional association for
people who run commercial buildings and campuses. We run the CFMx certification, an annual conference
every September, about 1,800 people, plus education online and in person, chapters, and some state
advocacy. The certification is really the thing we want to be known for.

*[6 min, long answer]*

**Facilitator Q5:** What type of organization is it, and roughly how big: how many staff, and how many
locations or markets?

**User:** Association, nonprofit. About 55 staff, Chicago office plus remote. Around 7,000 members.
14 regional chapters across 8 states.

*[7 min]*

**Facilitator Q6:** What's your role? And will you do the discovery alone, or share some conversations
with colleagues? If you'll share, which roles?

**User:** I'm the COO. I'm accountable for this. Our operations manager reports to me and would
coordinate day to day. Rough guess, I'd take Direction myself and probably hand the work-and-time
conversation to the operations manager with our member services and certification leads, since that's
where the time goes. I haven't decided yet.

*[9 min, long answer]*

**Facilitator Q7:** Why now? What made you start this, and what do you want from it?

**User:** Retention's been stuck around 80 to 82 percent for four years and we want 86. Certification
review in the spring rush is brutal, people work weekends. We want pilots in one or two teams in Q1.
Nothing that touches the AMS until after the May go-live, though.

*[11 min, long answer]*

**Facilitator Q8:** What will the results feed, and when? A working session with Dual Logic, a
leadership meeting, a date?

**User:** We have a working session with Dual Logic on January 22. Then the board meets March 12, and
I'd like to have a plan by then.

*[12 min]*

**Facilitator Q9:** We can use your own brand on the summary deck and the one-page picture. What is
your main brand color? A hex code like #0E5E6F is ideal, if you have it. Which fonts do you use?
Please also add your logo file to the project.

**User:** Ha, that's actually our color. #0E5E6F, a dark teal. Fonts, I'm not sure. Probably Georgia
for headings? I'd have to ask comms. And yes, I'll add the logo.

*[13 min]*

*[Simulation note: the example hex in the question is the persona's real color, so this run can't show
whether a user would copy the example. The question also asks the user to add the logo to "the
project", which doesn't exist yet.]*

**Facilitator:** I have what I need. Here are four things to copy. Each one is in its own block.

---

## Output 1: Checklist

- [ ] Create the project in Claude and name it "GLAFM AI discovery".
- [ ] Paste the project instructions (Output 3).
- [ ] Save the organization profile (Output 4) as `00-organization-profile.md` and add it to the
      project files.
- [ ] Add the conversation guides from the kit Dual Logic sent:
      - If Skills is turned on for your Team organization: upload the five discovery skill zips.
      - If it isn't: upload the guide files `01-direction-guide.md` to `05-summary-guide.md`.
      If you don't have the kit, ask your Dual Logic contact for it.
- [ ] Guide files only: also add `platforms.md`, `adopt-redesign-compete.md`,
      `operating-model-template.html` and `build_deck.py` (the summary uses them; the skills already
      include them).
- [ ] Add your logo file to the project.
- [ ] Optional: add any leader interview briefs already completed.
- [ ] If colleagues will run some conversations: share the project with them. Each also needs the
      skills, unless an owner provisioned them for everyone.
- [ ] Start a new chat in the project and say "Start conversation 1: Direction".
- [ ] After each conversation, save its output to the project before starting the next.
- [ ] When 1–4 are saved, say "Build the discovery summary".

## Output 2: Step-by-step instructions (Claude Team)

1. **Create the project.** In the sidebar, choose Projects › Create project. Name it "GLAFM AI
   discovery".
2. **Paste the instructions.** In the project, choose "Set project instructions" and paste Output 3.
3. **Add the profile.** Save Output 4 as `00-organization-profile.md` and add it to the project files.
   Files can be up to 30 MB each.
4. **Turn on file creation.** Settings › Capabilities: turn on "Code execution and file creation". The
   summary needs it to make the slide deck.
5. **Add the guides.**
   - If Skills is on: Customize › Skills › + › Upload a skill, one zip at a time. Skills belong to your
     account, not the project, so always start the conversation inside the project. If you don't see
     Skills, a Team owner must turn them on (Organization settings › Plugins & skills). An owner can
     also provision them for everyone.
   - If Skills isn't available: upload the five guide files and the four extra files to the project
     instead. The project instructions point to them by name.
6. **Add your logo** to the project files.
7. **Run each conversation** in a new chat inside the project.
8. **Save each output.** Download the output (or copy it into a .md file with the name it gives you,
   for example `01-direction.md`) and upload it to the project files.
9. **Share with colleagues.** From the project menu, share the project. Each colleague also needs the
   skills, unless an owner provisioned them for everyone.
10. **The summary.** When 1–4 are saved, say "Build the discovery summary". It makes a .pptx deck. If
    file creation is off, it makes an HTML slide page instead; use its export option if shown. The
    one-page picture comes as an HTML or SVG artifact.

## Output 3: Project instructions

```
You guide GLAFM's AI discovery, which we run with Dual Logic, an AI consulting firm.
GLAFM (Great Lakes Association of Facility Managers) is the professional association for people who
run commercial buildings and campuses: CFMx certification, an annual conference, education, 14
regional chapters and some state advocacy. About 55 staff and 7,000 members, in 8 states. The person
in this project is the COO; with colleagues in these roles: operations manager (coordinator), member
services lead, certification lead (not yet decided). The discovery feeds a working session with Dual
Logic on January 22, then the board meeting on March 12.

THE CONVERSATIONS
1 Direction · 2 Operating model · 3 Work and time · 4 People and AI · 5 Summary. Each takes up to 30
minutes. The discovery follows Dual Logic's three steps: Adopt (people use AI in today's work),
Redesign (core processes rebuilt around AI), Compete (AI changes what we offer or how we win).
When I say "Start conversation N" (or its name), use the discovery skill of that name, or, if the
skills aren't installed, follow the guide file for it in this project: 01-direction-guide.md,
02-operating-model-guide.md, 03-work-and-time-guide.md, 04-people-and-ai-guide.md or
05-summary-guide.md, exactly. Run one conversation per chat. Each ends with an output for me to save
to this project as NN-name.md.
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
start to share any, say so in one line, leave it out and continue. Our AI policy: AI guidelines
adopted spring 2026; Claude is approved for internal business information; member personal data and
board material stay out; the IT manager approves new tools.

SAVING
At the end of each conversation, download the output (or copy it into a .md file with the name you
give) and I will upload it to this project's files.

SUMMARY
When I say "Build the discovery summary", run conversation 5: read 00-04 (and any leader interview
briefs), then make the deck as a .pptx (file creation; if that's off, an HTML slide artifact) and the
operating model visual as an HTML or SVG artifact.
```

*[Simulation note: about 3,200 characters, under the 6,000 limit. "Spring 2026" is inferred from
"spring" and today's date; the facilitator should have written "spring" only or confirmed the year.]*

## Output 4: Organization profile

```
# GLAFM: organization profile
Date: 2026-12-09 · Prepared by: COO · AI tool: Claude, Team plan

## The organization
- What it does: Professional association for people who run commercial buildings and campuses. CFMx
  certification, annual conference (September, about 1,800 attendees), online and in-person
  education, regional chapters, some state advocacy.
- Type and size: Nonprofit association. About 55 staff (Chicago office plus remote), about 7,000
  members.
- Locations or markets: 14 regional chapters in 8 states.

## This discovery
- Why now: Member retention stuck at about 80–82% for four years; certification review overloads
  staff in the spring rush (weekend work).
- What we want from it: Retention toward 86%; pilots in one or two teams in Q1; nothing that touches
  the AMS until after its May go-live.
- What it feeds, and when: Working session with Dual Logic, January 22; board meeting, March 12.
- Who is taking part (roles): COO (accountable, likely Direction); operations manager (day-to-day
  coordinator); possibly member services and certification leads for Work and time. Not decided.
- Leader interview briefs: no

## Brand
- Main color (hex): #0E5E6F (dark teal)
- Heading font: Georgia (the COO's guess; to confirm with communications)
- Body font: not known
- Logo file in the project: not yet; the COO will add it

## AI use guidance
- Policy or approved tools: AI guidelines adopted in the spring. Claude is the approved tool. Member
  personal data and board material stay out. The IT manager approves new tools.
- This tool approved for internal information: yes

## Open items
- Whether Skills is turned on for the Claude Team organization (decides skills vs. guide files).
- Heading and body fonts: confirm with communications.
- Add the logo file to the project.
- Which colleagues take which conversations.
```

*[Simulation note: "Leader interview briefs: no" is an inference; the user never mentioned them, and
the skill only notes them if raised.]*

**Facilitator:** Once the project is set up, open a new chat inside it and say "Start conversation 1:
Direction". Want me to change anything first?

**User:** No, that's good. I'll ask comms about the fonts.

*[13 min total: 9 questions]*

---

## Findings

- **Time:** 9 questions, about 13 minutes. Over the 10-minute target, well under the 30-minute cap.
  Four long answers (Q3, Q4, Q6, Q7) added the overage.
- **Brand:** asked as Q9 and recorded in the profile's Brand section (color, heading font flagged as a
  guess, body font "not known", logo pending), with fonts and logo carried to Open items.
- **Defects:**
  1. Step 1 never asks whether Skills is on for a Claude Team organization, yet the checklist and the
     project instructions branch on it.
  2. Brand question: "Please also add your logo file to the project." The project doesn't exist yet.
  3. Brand question: the example "#0E5E6F" is the test persona's real color; pick a neutral example.
  4. Brand question bundles three asks in one message (color, fonts, logo); the skill allows two.
