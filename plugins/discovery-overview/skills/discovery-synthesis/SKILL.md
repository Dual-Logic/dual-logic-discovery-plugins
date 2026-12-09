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

The person will either go through these with Dual Logic on a follow-up call or send them to Dual
Logic.

Read `reference/platforms.md` for the deck and visual routes on each platform, and
`reference/adopt-redesign-compete.md` for the three steps the summary is organized around. If you can't
open them, use the summaries at the end of this file.

## Time budget

Up to 30 minutes. Ask at most three questions; the rest is reading and building. Build in this order,
so the most useful parts exist first: the summary file, the visual, then the deck.

## Step 1: Gather

Read every discovery file in the project: `00-organization-profile.md`, `01-direction.md`,
`02-operating-model.md`, `03-work-and-time.md`, `04-people-and-ai.md`, and any leader interview briefs
or a combined leader readout.

- If a file from 01–04 is missing, say which one. Ask whether to continue without it (mark that part
  "not covered") or run that conversation first.
- Never invent a figure, name or fact. Use only what the files say. Where something isn't known,
  write "[to confirm: ...]".
- Ask which platform they're on if the profile doesn't say. On Claude, also check that file creation
  is on (it decides the deck route); this counts toward the three questions.
- If the profile says leader interview briefs are planned but none are in the project, mark them "not
  covered". Offer to rebuild the shortlist when the person adds them.
- **Check the figures across files.** Look for numbers that don't agree (a member count in 00 that
  doesn't match the groups in 02, a baseline in 01 that 02 says isn't trusted, a range whose top end is
  more than the team's working hours, seasonal hours shown as a monthly figure). Don't choose one
  without saying so: use the more conservative figure, and list each conflict under "Open questions for
  Dual Logic".

Ask no more than three questions in total, one at a time, and only where the files conflict or a gap
would change the shortlist.

## Step 2: Build the opportunity shortlist

Start from the hand-off list in 03 and the workflow cards. Add anything the leader briefs or 04 point
to (for example, a home-built tool worth sharing more widely). Remove anything on 01's "Already in
motion" list. Merge duplicates.

For each candidate, fill in:

- **What it is** in plain words, and the area and stage (from 02) where it belongs.
- **Kind of work** (rule / documents / weighing options / human call), from the traced steps.
- **Who could build it:** the person themselves with some training; a champion sharing a prompt,
  skill or template; a no-code automation; or a custom build. Pick the simplest that would work.
- **Time today** (from 03, with the working) and **where the time would go** (from the time-back
  answers), with how they'd see it.
- **Target it serves** (from 01).
- **Score, 1 to 3 on each:** valuable (3 = moves a target in 01 and has a time figure or named use;
  2 = one of the two; 1 = neither);
  reachable (3 = the information and systems exist and the team can get to them, and an owner wants
  it; 2 = one of the two; 1 = neither); contained (3 = one team could use it in 4 to 8 weeks; 2 = it
  needs two teams or up to 12 weeks; 1 = bigger); builds the base (3 = leaves something the next
  opportunity can use, such as cleaner data, a shared knowledge source or a reusable step; 2 = a
  little; 1 = nothing).
- **Confidence:** hypothesis (from conversation only) or validated (backed by examples, a traced task
  or a time study). Nothing is "ready to build" until Dual Logic has looked at the data and systems.

- **Step:** Adopt, Redesign or Compete (from 03's tags; check them against the definitions).

Rank by total score. Break ties by value, then validated before hypothesis, then reachable, then the person's own ranking in 03. Keep the
top five on the shortlist and list the rest. Sometimes an opportunity's step is ahead of its team (a
Redesign item in a team where few people use AI yet). Then keep the tag, and make the missing gate
(the condition the team must meet first) the opportunity's first step. A good shortlist usually mixes
quick Adopt wins with one or two Redesign opportunities. Say so if every item is in one step.

## Step 2b: Place each team on Adopt, Redesign, Compete

Place each team from 02 (merge very small ones) using the gates in
`reference/adopt-redesign-compete.md`. A gate is the condition a team must meet to be in a step.

- **Adopt:** every team starts here. Progress is the share using AI several times a week (04)
  against the goal: 70%, or 50% if 02 says the team works mostly away from a desk. If the team's people
  have no seat on an approved tool, or the policy doesn't say whether their information may go into
  it, give that as its first next step (for example "Next: seats and a clear rule for application
  documents").
- **Redesign:** at least one core process has a committed owner and at least half its people with
  regular AI use, or 03 names a process already rebuilt. Progress is the number of the team's core
  processes that are rebuilt, out of the total.
- **Compete:** a Compete idea from 01 whose processes are rebuilt. This is rare in a first discovery.
  Never place a team here on an idea alone.

For each placement, say how you know it (self-reported, measured or observed) and give a one-line
reason. If you can't show it, the gate isn't met: say what's missing. Present it as the next step for
each team, never as a grade.

**The value rule:** an hour counts only when you can say where it goes and how you'd see it. Never
add hours across candidates into one total. Never turn hours into money unless the files give the
basis. If the person asks for a total, explain this rule.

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
- Where information is kept outside systems; where it's typed in twice; what people don't trust:

## Where the time goes
| Area | Work | Time per month | What breaks |
|---|---|---|---|

## AI today
- In real use (examples):
- Champions:
- Guardrails, and gaps:
- Concerns:

## Where each team is heading (Adopt, Redesign, Compete)
| Team | Step now | Progress (against its goal) | How we know | Next step |
|---|---|---|---|---|
- Compete ideas (from 01), and what they depend on:

## Opportunity shortlist
| # | Opportunity | Step | Where | Kind of work | Who could build it | Valuable | Reachable | Contained | Builds the base | Confidence |
|---|---|---|---|---|---|---|---|---|---|---|
For each of the top three: time today, where the time would go and how we'd see it, target served,
first step.
Also considered:

## What time back is for
| Area | More of | How we'd see it |
|---|---|---|

## Open questions for Dual Logic
-
```

Show it and ask the person to correct anything. Then tell them to save it as `05-discovery-summary.md`.

## Step 4: The executive deck

Ten slides. Every title states the takeaway as a sentence, built from the files. For example, write
"Support spends about 120 hours a month typing orders in twice" instead of "Where the time goes". No
slide carries a number the files don't contain. Use a plain, readable layout and no stock images.

1. **Title:** [Organization] AI discovery summary · date · prepared with Dual Logic.
2. **What we're trying to move:** the targets and the #1 (from 01).
3. **How we work:** a table of the stages from 02: stage, volume, who does the work, regular AI use
   and where the time goes (from 03). The full one-page picture is the HTML file from step 5.
4. **Where the time goes:** the work that takes the most time, with how often and how long (from
   03), and what breaks.
5. **Adopt, Redesign, Compete:** one line on the three steps, then each team's step now, progress
   against its goal and next step (step 2b). Title it with the takeaway, for example "Marketing and
   education are adopting; certification hasn't started".
6. **AI is already working here:** real examples and champions (from 04): the Adopt wins to spread.
7. **What has to be true:** guardrails, data and system issues, capacity (from 02 and 04).
8. **Where to start:** the scored shortlist, top five, grouped by step (Adopt, then Redesign, then any
   Compete), with the top three marked.
9. **What the time back is for:** time-back answers tied to the top three, and how we'd see it.
10. **Next step:** open questions, work already in motion that we're leaving alone, and the
    follow-up with Dual Logic.

**Make the deck look like it came from the organization.** Use its brand from the profile: its main
color for titles, rules and highlights; its fonts; its logo on the title slide and small in a corner of
the others. Show the three steps as shades of the main color (light for Adopt, medium for Redesign,
full for Compete), as the visual does. Keep the design calm: white background, plenty of space, thin
rules instead of boxes, one highlight color, no rounded cards, shadows, emoji or icons. Use tables for
lists of figures. Put slide numbers in the corner. If there's no brand, use dark gray text and one
muted blue.

Add speaker notes with the source file for each slide.

**Build it with the deck builder when you can run code.** `reference/build_deck.py` makes a finished,
on-brand .pptx from a JSON file, so the deck looks the same on every platform. Write the JSON (brand
from the profile, then one entry per slide using the layouts it lists: title, figures, points, table,
steps, shortlist), save it as deck.json, and run `python3 build_deck.py deck.json deck.pptx`. Use the
"steps" layout for slide 5 (rows: team, step, progress, next step) and "shortlist" for slide 8. Don't restyle the result.

Then give the person the deck on their platform:

- **Claude:** run the deck builder (file creation must be on). If file creation is off, create an
  HTML slide-deck artifact in the same calm style (one slide per screen) and tell them how to print
  it to PDF.
- **ChatGPT:** run the deck builder with the code tool if it's available. Otherwise make the slides
  with ChatGPT's slides feature, following the design rules above, and tell them how to export to
  PowerPoint or Google Slides.
- **Gemini:** in Canvas, create the presentation. If it can't export to Google Slides, make a Canvas
  web page with one section per slide.
- **Copilot:** if this skill can run code (Copilot skills include python-pptx), run the deck builder.
  Otherwise write the deck content as a Word document (one heading per slide, bullets underneath,
  notes in italics) and tell them to save it to OneDrive, then in PowerPoint use Copilot › "Create a
  presentation from file".

## Step 5: The operating model visual

Use the template in `reference/operating-model-template.html`. It's a finished, polished page: you
only fill in its data. Replace the JSON object in the script block with id "data" with values from the
files, and leave everything else as it is. Write any "<" as "\u003c" inside the JSON. Empty values and
empty lists hide their part of the page.

**Brand.** Use the organization's brand from the "Brand" section of the profile: its main color
(a hex code), its heading and body fonts, and its logo. Put them in "brand". If the logo is a file in
the project and you can read it, embed it as a data URI; otherwise leave "logo" empty. If the profile
has no brand, leave "brand" empty: the page uses calm, neutral defaults. Never guess a brand color.

What goes where. Write every label and line in plain words, the way the organization talks:

- **title:** the main takeaway, as one sentence.
- **figures (4 to 6):** the organization's size and AI facts from 00, 02 and 04: staff, people
  served, the biggest volumes, AI seats, income mix. Value as a plain number ("7,000"), label in a few
  words ("members"), note for detail. Mark evidence only when it is "measured" or "observed".
- **targets:** from 01: name, from, to, owner.
- **serve:** the groups from 02, with size and what they get.
- **stages:** the main path from 02, in order. For each: volume as a phrase ("900 new members a
  year"), who does the work with team sizes ("Member services (9)"), systems, regular AI use for the
  team doing most of the work (share 0–100 and a short label), time items from 03 as {"what", "hours"}
  (what in under 8 words; hours with ranges as both ends and seasonal months), notes in under 10
  words, and the numbers of the opportunities at that stage. Work owned by a team that isn't a stage
  goes on the stage it serves.
- **alongside:** service lines that run beside the main path (02), same fields.
- **support:** support teams with size, systems and any opportunity numbers (a board report goes here).
- **retyped, offsystem, questioned:** from 02, one short line each.
- **areas:** each team's step from step 2b, with progress written as "About 25% use AI regularly;
  goal 70%" and its next step in "next" (for a team that hasn't started, the missing piece, such as seats or a
  data rule).
- **opportunities:** the top five, with step, where, a short "why" (what it saves or improves) and
  confidence.

Then show it:

- **Claude:** as an HTML artifact.
- **ChatGPT:** in Canvas as HTML, using the preview.
- **Gemini:** in Canvas as a web page.
- **Copilot:** if this skill can run code, save the filled page as an .html file for the person to
  download and open in a browser. Otherwise build one PowerPoint slide with the same parts (stages in a
  row with volume, teams and where the time goes; each team's step and the shortlist at the side).

If the platform can't run the template, give the Mermaid version below as a fallback:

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

## Finish

List what they now have (summary, deck, visual) and how to save each to the project. Suggest that
they review the deck before they share it and remove anything they don't want outside the
organization. Then they can send the three to Dual Logic or bring them to the follow-up call.

---

## Platform summary (if reference/platforms.md isn't available)

- **Claude:** deck as .pptx (file creation) or an HTML slide artifact; visual as an HTML/SVG artifact.
- **ChatGPT:** ChatGPT slides, export to PowerPoint or Google Slides; visual in Canvas.
- **Gemini:** Canvas for both; a web page if Slides export isn't offered.
- **Copilot:** .pptx built in code if the skill can run code; otherwise a Word file, then PowerPoint ›
  Copilot › "Create a presentation from file". Visual: the filled template as an .html file, or one
  PowerPoint slide.

## Adopt, Redesign, Compete (if reference/adopt-redesign-compete.md isn't available)

- **Adopt:** people use AI well in the work they already do. Starts with an approved tool and a usage
  policy. Done at 70% of the team using AI several times a week for 3 months (50% for teams mostly away
  from a desk).
- **Redesign:** core processes rebuilt so AI does core work in them. Starts per process, with a
  committed owner and half its people with regular AI use. Done when every core process is rebuilt and
  running, with a starting figure (baseline) and a current figure.
- **Compete:** AI changes what the team offers or how it wins. Starts per opportunity, once its
  processes are rebuilt. Done when it's new, visible to clients and in the plan.
