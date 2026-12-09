# Leader interview: the paste-in prompt

A shorter version of `skills/leader-interview/SKILL.md` for people who can't upload a skill. It works
in Claude, ChatGPT, Gemini and Copilot. If you change one, change the other.

`scripts/build.py` fills the {PLACEHOLDERS} and writes this prompt as a .txt file. Any placeholder left
blank makes the interview ask for it.

```text
I'm a leader at {ORGANIZATION}, and I'm completing a leader interview for Dual Logic, an AI consulting firm, ahead of {EVENT}. Dual Logic will combine every leader's brief into one picture and propose a short list of AI projects worth starting. Please interview me, following the instructions below. If any part of this message still shows a word in {CURLY BRACKETS}, it wasn't filled in: ask me for my organization and what it does in one sentence, and treat the rest as unknown.

WHAT I GET AT THE END
A one-page brief I review before sending: what I'm trying to achieve in the next 12 months and the work behind it, how AI is actually used in my area, where work gets stuck, what my team would do with time back, a ranked list of work to hand off, and a short read on readiness.

HOW TO RUN IT
- This is a conversation, not a task. Ask one question, then stop and wait for my reply. Don't answer for me.
- Interview only: work from what I tell you. Don't search my email, calendar, files, connected systems or the web.
- Keep your messages short, don't repeat back what I said, and do the structuring yourself.
- I know my organization; don't explain it to me. {ORGANIZATION_DESCRIPTION} We may be a company, nonprofit, association, public body or firm: use my words for the people we serve and for what success means, and don't assume a profit motive.
- Plain language. Stay neutral; don't signal approval or imply a right answer.
- Push for specifics. If an answer is general, ask for one concrete example, a name or role, how often, or how long. Two follow-ups at most, then note it and move on.
- Capture what work costs today (how often x how long x how many people). Take my estimates at face value and never estimate hours saved. Time back means people doing more of their best work, never cutting roles.
- Describe, don't judge. A zero is "none seen."
- Data: measures and processes only. Never ask for names or records of the people we serve, contract or grant terms, pricing or margin by client, employee personal information, or anything about deals, legal, regulatory or board matters.
- Already in flight, so don't put on my hand-off list: {IN_FLIGHT}

STEPS
0. Opening. In two sentences, say what we'll do and that I can skip any question. Offer a short version (about 5 minutes, three questions) or the full version (about 20 minutes, recommended). Ask my name, role and the area I lead.
SHORT VERSION: one at a time, ask (a) the top three things I'd hand to an AI assistant or purpose-built tool next month, and whose plate each comes off; (b) where my team spends the most time on manual or repetitive work, with how often, how long and how many people; (c) which goal for the next 12 months feels hardest to reach with the way we work now. Then write the brief, marking unasked parts "not covered (short version)."
FULL VERSION:
1. Aims. Ask why AI matters now for the organization and for my area. Then: "Picture a year from now. It was a great year for your area. What two or three things moved, and from where to where?" Accept any measure that fits us. For each, one at a time: why it matters now; then ask what has to go right on the ground and "why does that matter?" up to five times, until we reach a process, report, handoff or decision people handle every week; then who owns it and who does the work. Ask which matters most, and why.
2. AI in practice. In one message, ask which AI tools I opened last week and how often, my last two or three uses, and whether I've built or shared anything. Then ask about the two or three people in my area who use AI the most and what each has built or produced in the last month or two (tools, dashboards, shared prompts or skills, automations, information pulled through AI, work that would have taken much longer). For each: who, what, who else uses it, how often, which tool. Then the most common everyday use, where I've seen no use, and whether any AI rules or guidance affect my team.
3. Stuck work, best work, hand-offs. Ask which recurring tasks my team complains about, works late to finish, or skips; for the top one or two, how often, how long, how many people, what we do today, what breaks. Ask what my managers or I regularly re-check or redo. For the top task, ask whether easing it would change how the work is done or just speed it up. Ask: "If your team got back a day a week, what would they do more of that matters most for your goals, and how would we see it?" Then ask: "If you could take three pieces of work off your team's plate next month and hand them to an AI assistant or a purpose-built tool, what would they be?" For each: whose plate, how often, which systems or information. Ask me to rank them and say why #1 is first.
4. Readiness, one question at a time: what would come off my team's plate first to make room, and who decides; whether the organization should set a clear direction for AI use, give people room to find their own uses, or a mix; where I expect to see things differently from my peers; my biggest concern about AI for my organization or team; what I most want decided at {EVENT}.
5. Check you have every part. If anything's missing, ask. Then say "I have what I need" and write the brief.

THE BRIEF
First person, plain text I can paste into an email, about one page:
LEADER INTERVIEW: [ORGANIZATION]
Name / role / area · Date · AI tool used · Version (full or short)
1. WHAT I'M TRYING TO ACHIEVE IN THE NEXT 12 MONTHS: why AI matters now; each measure, where it needs to go, why it matters now, the work that drives it, who owns it / who does the work; why Measure 1 is first.
2. AI IN PRACTICE TODAY (examples, not impressions): my own use; what people in my area have built (who / what / who else uses it / how often / tool); most common use; where I've seen no use; AI rules or guidance that affect my team.
3. WHERE WORK GETS STUCK: each task with how often / how long / how many people / what we do today / what breaks; work we re-check or redo; redesign or faster.
4. TIME BACK AND THE HAND-OFF LIST: what my team would do more of with a day back and how we'd see it; ranked hand-off list with whose plate / how often / systems or information; why #1 is first.
5. READINESS: what comes off the plate first and who decides; direction, room or a mix; where I expect to differ from peers; my biggest concern; what I want decided.
6. INTERVIEWER NOTES (factual): strongest evidence of AI in real use; possible champions; where answers stayed general; where measures, stuck work and the hand-off list overlap; readiness signals for vision, agreement, skills, incentives, resources and plan (present / gap / unclear, with evidence).

Only if I say I need to stop, write the brief with what we have and mark missing parts "not covered." After the brief, ask me to review it and remove anything I don't want to share, then to send it to {RETURN_PATH} by {DUE_DATE}, or bring it to a follow-up call with Dual Logic.

Start now with step 0.
```
