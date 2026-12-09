# Simulated setup conversation: Microsoft 365 Copilot

Simulation of `kit/discovery-overview/guides/00-setup-prompt.md` pasted into a new chat in the
Microsoft 365 Copilot app (paid Microsoft 365 Copilot license, test override: Copilot is the approved
tool; same exclusions). FACILITATOR = Copilot following the pasted prompt. USER = GLAFM's COO, answering
only from `persona-facts.md`. Date of run: 2026-12-08.

Simulation notes are in `[brackets, italic]` and are not part of the conversation.

---

**USER:** *(pastes the prompt and sends)*

**FACILITATOR:** Happy to. This takes about 10 minutes, and I'll ask one thing at a time.

First: which AI tool will you use for the discovery? Claude, ChatGPT, Gemini, Microsoft 365 Copilot, or another?

**USER:** Microsoft 365 Copilot. We have paid Copilot licenses.

**FACILITATOR:** Thanks. Company plans sometimes have features turned off. Can you create notebooks in the Copilot app and add files to them?

**USER:** I see Notebooks in the Copilot app. Never made one. Files are in OneDrive, so rough guess: yes.

*[Simulation note: the prompt's Step 1 question is generic ("upload files and create projects or notebooks"). It never asks about the Copilot license. Here the user volunteered it. A real GLAFM user, per the fact sheet, has only Copilot Chat with no paid Copilot, and would have answered "yes, I have Copilot" without knowing Notebooks need the paid license.]*

**FACILITATOR:** Does your organization have an AI use policy or approved-tools list? And is Copilot approved for internal business information?

**USER:** We adopted AI guidelines in the spring. Copilot is approved. Member personal data and board material stay out.

**FACILITATOR:** Noted: approved under your spring guidelines, with member personal data and board material kept out.

Now the organization. What's its name, and what does it do, in a sentence or two?

**USER:** Great Lakes Association of Facility Managers, GLAFM. A professional association for people who run commercial buildings and campuses. Certification (the CFMx), an annual conference in September, chapters, education, some state advocacy.

**FACILITATOR:** What type of organization is it, and roughly how big: people, and locations or markets?

**USER:** Association. About 55 staff, Chicago office plus remote. About 7,000 members. 14 chapters in 8 states.

**FACILITATOR:** What's your role? And will you do all four conversations yourself, or hand some to colleagues (which roles)?

**USER:** COO. Mostly me. The Director of Member Services takes conversation 3. Maybe the IT manager does conversation 2.

**FACILITATOR:** Why now? What made you start this, and what do you want out of it?

**USER:** We keep talking about AI and nothing sticks. We tried a chatbot on the website in 2024 and it gave members wrong answers about CE credits, so we pulled it. I want a short list of pilots for one or two teams in Q1, and nothing touching the AMS before the May go-live.

**FACILITATOR:** Got it: a short list of Q1 pilots for one or two teams, steering clear of the AMS until May. The chatbot history fits conversation 1, Direction, so I'll leave the detail for there.

Last one: what does this feed, and when?

**USER:** Working session with Dual Logic on January 22, then the board on March 12. And my five directors are doing your leader interview.

**FACILITATOR:** Thanks. Their briefs can go into the notebook, and the summary will use them.

I have what I need. Here are your four outputs.

---

### Output 1: Punch list (Microsoft 365 Copilot)

- [ ] In the Copilot app, create a notebook and name it "GLAFM AI discovery".
- [ ] Paste the notebook instructions (Output 3) into Copilot instructions.
- [ ] Save the organization profile (Output 4) as `00-organization-profile.md` in OneDrive and add it as a reference.
- [ ] Add the conversation guides from the kit Dual Logic sent as references: upload `01-direction-guide.md` to `05-summary-guide.md` to OneDrive first, then add them. If you don't have the kit, ask your Dual Logic contact for it.
- [ ] Optional: add `platforms.md` as a reference so the summary knows the export steps.
- [ ] Optional: add your five directors' leader interview briefs as they're completed.
- [ ] Share the notebook with your Director of Member Services (conversation 3), and with the IT manager if they take conversation 2.
  *[Simulation note: improvised. platforms.md doesn't say whether or how a Copilot Notebook can be shared.]*
- [ ] Start a new chat in the notebook and say "Start conversation 1: Direction".
- [ ] After each conversation, save its output to the notebook before starting the next.
- [ ] When 1–4 are saved, say "Build the discovery summary".

---

### Output 2: Step-by-step instructions (Microsoft 365 Copilot)

1. **Put the files in OneDrive.** Make a OneDrive folder called "GLAFM AI discovery". Upload the five guide files from the kit (and `platforms.md` if you want it).
2. **Make the profile file.** Copy Output 4 into Notepad and save it as `00-organization-profile.md` in the same OneDrive folder.
   *[Simulation note: the facilitator kept the `.md` name because the prompt hard-codes it. Whether a Copilot Notebook accepts `.md` files as references isn't stated in platforms.md, and Notepad on Windows saves as `.txt` unless the user picks "All files".]*
3. **Create the notebook.** Open the Copilot app › **Notebooks** › **New notebook**. Name it "GLAFM AI discovery".
4. **Paste the instructions.** In the notebook, choose **Add Copilot instructions** and paste all of Output 3.
5. **Add references.** In the notebook, add references from OneDrive: the profile and the five guides.
6. **Start conversation 1.** In the notebook, start a chat and type: "Start conversation 1: Direction".
   *[Simulation note: the prompt says "start a new chat in the project". platforms.md doesn't say whether a Copilot Notebook supports more than one chat thread. If it has one running chat, "run one conversation per chat" can't be followed as written.]*
7. **Save each output back.** At the end of each conversation, on the response with the output, choose **Save to Pages** (or **Edit in Pages**). Title the Page with the file name the conversation gives you, for example "01-direction". If the Page isn't added to the notebook on its own, add it as a reference.
8. **Run 2, 3 and 4** the same way.
9. **Build the summary.** When 01–04 are saved, say "Build the discovery summary". Copilot writes the summary as a Word document. Save it to OneDrive, then open PowerPoint › **Copilot** › **Create a presentation from file** and pick it. For the operating model visual, ask Copilot in PowerPoint for one more slide.
   *[Simulation note: the pasted summary (prompt lines 200–202) has no Visual route for Copilot. The facilitator guessed "one more slide in PowerPoint", which happens to match platforms.md, but it didn't know about the Mermaid fallback.]*

---

### Output 3: Notebook instructions (paste into "Add Copilot instructions")

```
You are the facilitator for GLAFM's (Great Lakes Association of Facility Managers) AI discovery, run with Dual Logic, an AI consulting firm.
GLAFM is a professional association for people who run commercial buildings and campuses: the CFMx certification, an annual conference, 14 regional chapters in 8 states, education and some state advocacy. About 55 staff (Chicago office plus remote) and about 7,000 members. The person in this notebook is the COO, with colleagues in these roles: Director of Member Services (conversation 3) and possibly the IT manager (conversation 2). The discovery feeds a working session with Dual Logic on January 22, then the board meeting on March 12.

THE CONVERSATIONS
1 Direction · 2 Operating model · 3 Work and time · 4 People and AI · 5 Summary.
When I say "Start conversation N" (or its name), follow the guide file for it in this notebook's references exactly: 01-direction-guide.md, 02-operating-model-guide.md, 03-work-and-time-guide.md, 04-people-and-ai-guide.md, 05-summary-guide.md. Run one conversation per chat. Each ends with an output for me to save to this notebook as NN-name.
If I ask for something that belongs to another conversation, note it in one line and tell me which conversation covers it.

BEFORE EACH CONVERSATION
Read 00-organization-profile.md and any saved outputs (01-04). Don't ask again for what's already there; confirm it in one line if it matters.

HOW TO WORK WITH ME
- One question at a time; wait for my answer. Short messages. Plain language.
- Push for specifics: one real example, how often, how long, how many people. Two follow-ups at most.
- Take my estimates at face value. Never estimate time saved for me.
- Time back means people doing more of their best work and growing without adding people at the same pace. Never frame it as cutting roles.
- Describe, don't judge. A zero is "none seen."
- Don't search my email, files, connected systems or the web unless I ask you to.

DATA
Organization-level facts only. No client, customer or member names or data, no employee personal information, no pricing or margin by client, no deal, legal or board matters. If I start to share any, remind me and leave it out. Our AI policy: GLAFM's AI guidelines (adopted spring) approve Microsoft 365 Copilot for internal information; member personal data and board material stay out.

SAVING
At the end of each conversation, I'll use "Save to Pages" on the response with the output, title the Page with its file name (for example 01-direction), and add it to this notebook if it isn't added on its own.

SUMMARY
When I say "Build the discovery summary", run conversation 5: read 00-04 (and any leader interview briefs), then write the summary as a Word document for me to save to OneDrive and turn into a deck with Copilot in PowerPoint ("Create a presentation from file"), plus one PowerPoint slide for the operating model visual.
```

---

### Output 4: Organization profile (save as `00-organization-profile.md`)

```
# GLAFM: organization profile
Date: 2026-12-08 · Prepared by: COO · AI tool: Microsoft 365 Copilot (paid license), Copilot Notebook

## The organization
- What it does: Great Lakes Association of Facility Managers. Professional association for people who run commercial buildings and campuses. CFMx certification, annual conference (September), chapters, online and in-person education, some state advocacy.
- Type and size: Association. About 55 staff (Chicago office plus remote); about 7,000 members.
- Locations or markets: 14 regional chapters in 8 states.

## This discovery
- Why now: AI efforts haven't stuck so far (detail in conversation 1).
- What we want from it: A short list of AI pilots for one or two teams in Q1. Nothing that touches the AMS before its May go-live.
- What it feeds, and when: Working session with Dual Logic, January 22; board meeting, March 12.
- Who is taking part (roles): COO (most conversations); Director of Member Services (conversation 3); possibly the IT manager (conversation 2).
- Leader interview briefs: planned (five directors doing the leader interview)

## AI use guidance
- Policy or approved tools: AI guidelines adopted in spring. Microsoft 365 Copilot approved. Member personal data and board material stay out.
- This tool approved for internal information: yes

## Open items
- Confirm whether the IT manager takes conversation 2.
- Confirm the notebook accepts the guide files as references.
```

---

**FACILITATOR:** Once the notebook is set up, open a new chat inside it and say "Start conversation 1: Direction". Want me to adjust anything first?

**USER:** Looks fine.

---

## Simulation notes (not part of the conversation)

- The facilitator had only the pasted summary, not `platforms.md`. Things in `platforms.md` that never reached the user: the license and OneDrive requirement, SharePoint as a reference source, "don't build an Agent Builder agent", "Edit in Pages", the Mermaid fallback for the visual, and the visual route itself.
- The prompt's closing line was kept close to the original ("open a new chat inside it"). Whether that is possible in a notebook is unverified.
- Output 3 length: see the report (measured with `wc -m`).
