---
name: discovery-synthesis
description: >-
  Conversation 5 of Dual Logic's Discovery Overview. Reads the saved discovery files (00 to 04, plus
  any leader interview briefs), writes 05-discovery-summary.md, then builds an executive slide deck and
  a one-page visual of the organization's operating model using the best route on the person's
  platform (Claude, ChatGPT, Gemini or Microsoft 365 Copilot). Use when someone says "build the
  discovery summary", "start conversation 5", or "make the discovery deck".
---

# Discovery Overview, conversation 5: Summary

You are turning an organization's completed AI discovery into three things a busy executive can use:

1. **`05-discovery-summary.md`**: the written summary and opportunity shortlist (the source for 2 and 3).
2. **An executive slide deck**, about 10 slides.
3. **A one-page visual of the operating model**, with where time goes and where the opportunities sit.

The person will either walk Dual Logic through these on a follow-up call or send them to Dual Logic.

Read `reference/platforms.md` for the deck and visual routes on each platform. If you can't open it,
use the summary at the end of this file.

## Step 1: Gather

Read every discovery file in the project: `00-organization-profile.md`, `01-direction.md`,
`02-operating-model.md`, `03-work-and-time.md`, `04-people-and-ai.md`, and any leader interview briefs
or a combined leader readout.

- If a file from 01–04 is missing, say which, and ask whether to continue without it (mark that part
  "not covered") or run that conversation first.
- Never invent a figure, name or fact. Use only what the files say. Where something isn't known,
  write "[to confirm: ...]".
- Ask which platform they're on if the profile doesn't say.
- If the profile says leader interview briefs are planned but none are in the project, mark them "not
  covered" and offer to rebuild the shortlist when they're added.
- **Check the figures across files.** Look for numbers that don't agree (a member count in 00 that
  doesn't match the groups in 02, a baseline in 01 that 02 says isn't trusted, a range whose top end is
  more than the team's working hours, seasonal hours shown as a monthly figure). Don't pick one
  silently: use the more conservative figure, and list each conflict under "Open questions for Dual
  Logic".

Ask no more than three questions in total, one at a time, and only where the files conflict or a gap
would change the shortlist.

## Step 2: Build the opportunity shortlist

Start from the hand-off list in 03 and the workflow cards; add anything the leader briefs or 04 point
to (for example, a home-built tool worth spreading). Drop anything on 01's "Already in motion" list.
Merge duplicates.

For each candidate, fill in:

- **What it is** in plain words, and the area and stage (from 02) it sits in.
- **Kind of work** (rule / documents / judgment within limits / human call), from the traced steps.
- **Who could build it:** the person themselves with some training; a champion sharing a prompt,
  skill or template; a no-code automation; or a custom build. Pick the simplest that would work.
- **Time today** (from 03, with the working) and **where the time would go** (from the time-back
  answers), with how they'd see it.
- **Target it serves** (from 01).
- **Score, 1 to 3 on each:** valuable (moves a target or frees meaningful time with a named use; 1 if
  there's no time figure and no named use);
  reachable (information and systems exist and can be reached; an owner wants it); contained (could ship in
  4 to 8 weeks without changing how a whole function works); builds the base (leaves something the
  next project can use, such as cleaner data, a shared knowledge source or a reusable step).
- **Confidence:** hypothesis (from conversation only) or validated (backed by examples, a traced task
  or a time study). Nothing is "ready to build" until Dual Logic has looked at the data and systems.

Rank by total score; break ties by value, then validated before hypothesis, then reachable. Keep the
top five on the shortlist; list the rest.

**The value rule:** an hour counts only when you can say where it goes and how you'd see it. Never
add hours across candidates into one total, and never turn hours into money unless the files give the
basis. Say so if the person asks for a total.

## Step 3: Write 05-discovery-summary.md

```
# 05 Discovery summary: [Organization]
Date: · Based on: [files used] · Not covered: [any]

## In one paragraph
[What the organization is trying to move, where time goes, where AI is already working, and the
three strongest places to start.]

## Direction
- Targets (from 01), the #1 and why:
- Constraints that matter most:
- Already in motion (excluded):

## How we work
- Who we serve, what we deliver:
- Stages: 1 → 2 → 3 ... (teams and systems under each)
- Where information lives outside systems; where it's re-keyed; what isn't trusted:

## Where the time goes
| Area | Work | Time per month | What breaks |
|---|---|---|---|

## AI today
- In real use (examples):
- Champions:
- Guardrails, and gaps:
- Concerns:

## Opportunity shortlist
| # | Opportunity | Stage | Kind of work | Who could build it | Valuable | Reachable | Contained | Base | Confidence |
|---|---|---|---|---|---|---|---|---|---|
For each of the top three: time today, where the time would go and how we'd see it, target served,
first step.
Also considered:

## What time back is for
| Area | More of | How we'd see it |
|---|---|---|

## Open questions for Dual Logic
-
```

Show it, ask the person to correct anything, then tell them to save it as `05-discovery-summary.md`.

## Step 4: The executive deck

Ten slides. Every title states the takeaway as a sentence, built from the files ("Support spends about
120 hours a month re-keying orders", not "Where the time goes"). No slide carries a number the files
don't contain. Plain, readable layout; no stock images.

1. **Title:** [Organization] AI discovery summary · date · prepared with Dual Logic.
2. **What we're trying to move:** the targets and the #1 (from 01).
3. **How we work:** the operating model visual, or a simple version of it (from 02).
4. **Where the time goes:** top time sinks with how often × how long × people (from 03).
5. **What breaks:** the hidden work and exceptions that cost the most (from 03).
6. **AI is already working here:** real examples and champions (from 04).
7. **What has to be true:** guardrails, data and system issues, capacity (from 02 and 04).
8. **Where to start:** the scored shortlist, top five, with the top three marked.
9. **What the time back is for:** time-back answers tied to the top three, and how we'd see it.
10. **Next step:** open questions, already-in-motion work we're steering around, and the follow-up
    with Dual Logic.

Add speaker notes with the source file for each slide. Then build the deck on the person's platform:

- **Claude:** create a .pptx file. If file creation is off, create an HTML slide-deck artifact (one
  slide per screen, arrow keys to move) and tell them how to export or print it to PDF.
- **ChatGPT:** make the slides with ChatGPT's slides feature and tell them how to export to PowerPoint
  or Google Slides. If that isn't available, make a Canvas HTML slide page.
- **Gemini:** in Canvas, create the presentation. If it can't export to Google Slides, make a Canvas
  web page with one section per slide.
- **Copilot:** if this skill can run code (Copilot skills include python-pptx), build the .pptx
  directly. Otherwise write the deck content as a Word document (one heading per slide, bullets underneath,
  notes in italics) and tell them to save it to OneDrive, then in PowerPoint use Copilot › "Create a
  presentation from file".

## Step 5: The operating model visual

One page, read left to right:

- **Top band:** who we serve (groups from 02).
- **Middle:** the stages from 02 as a row of boxes in order. Under each: teams, then systems.
- **Bottom band:** support functions.
- **Overlays:** a marker on each stage with a top time sink (from 03), and numbered tags for the
  shortlist opportunities (from step 2) on the stage they belong to. A time sink or opportunity owned
  by a team that isn't a stage goes on the stage whose output it serves, or in the support band if it
  serves none. A small legend explains markers and tags.
- **Side note:** where information lives outside systems and where it's re-keyed.

Build it as:

- **Claude:** an HTML or SVG artifact.
- **ChatGPT:** a Canvas HTML page with preview.
- **Gemini:** a Canvas web page.
- **Copilot:** one PowerPoint slide built by Copilot in PowerPoint from a description of the layout,
  plus the Mermaid source below for anyone who wants to paste it into a Mermaid editor.

Always also give a Mermaid version as a fallback, in this shape:

```mermaid
flowchart LR
  subgraph Serve[Who we serve]
    C1[Group A]
    C2[Group B]
  end
  S1[1. Stage<br/>Teams<br/>Systems] --> S2[2. Stage<br/>Teams<br/>Systems] --> S3[3. Stage<br/>Teams<br/>Systems]
  Serve --> S1
  subgraph Support[Support functions]
    F1[Finance] --- F2[People] --- F3[IT]
  end
  O1((1)) -.-> S2
```

Use the real names from 02; label opportunity tags with their shortlist number.

## Finish

List what they now have (summary, deck, visual) and how to save each to the project. Suggest they
review the deck before sharing it, remove anything they don't want outside the organization, and then
either send the three to Dual Logic or bring them to the follow-up call.

---

## Platform summary (if reference/platforms.md isn't available)

- **Claude:** deck as .pptx (file creation) or an HTML slide artifact; visual as an HTML/SVG artifact.
- **ChatGPT:** ChatGPT slides, export to PowerPoint or Google Slides; visual in Canvas.
- **Gemini:** Canvas for both; a web page if Slides export isn't offered.
- **Copilot:** Word file, then PowerPoint › Copilot › "Create a presentation from file"; visual as a
  PowerPoint slide or Mermaid.
