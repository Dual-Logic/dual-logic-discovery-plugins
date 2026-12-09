# What a Roadmap Looks Like — Worked Example

*A realistic example for a generic role — a Client Services Specialist. It's not a real person's
live work; a real roadmap will be in the person's own words, about their week. This is here so the
builder can calibrate "what good looks like," and so staff can see a strong result.*

*Bundled with the Roadmap-Builder skill; also loaded as knowledge in the shared project.*

*This example was built in Claude, so its build types are Claude's (Shortcut/Skill, Project). In
another AI tool, use that tool's build types from `reference/ai-tool.md`.*

---

```markdown
# My Personal AI Integration Roadmap

**Name:** Jordan Ellis (example)
**Role:** Client Services Specialist
**Team / function:** Client / Member Services
**Date:** 2026-07-24
**AI tool setup:** Claude · Custom instructions on · Workspace connector connected
**Built with:** Roadmap-Builder skill

---

## How I'll work with AI

- AI assists — it doesn't replace my judgment. I decide.
- I own everything I send or submit, whether or not AI helped write it.
- It should save time for me *and* the people downstream — not hand someone else cleanup.
- I review and check anything before it goes out.

## 1. My week — the work that repeats

| What I do regularly | Roughly / week | Why it's a candidate |
|---|---|---|
| Answering customer inquiries by email | ~3 hrs | Frequent (15+/wk), same question types, data-rich (I pull from our reference material + the CRM) |
| Building the weekly client status report | ~2.5 hrs | Recurring, effort-intensive, pulling the same numbers each time |
| Prepping for + writing up the client engagement meeting | ~1.5 hrs | Recurring meeting, predictable format |
| New-customer welcome + onboarding emails | ~2.5 hrs | Frequent, templated, in my voice |

*Not on the roadmap (and why):* one-off escalations and genuinely novel cases that don't follow a
pattern — too varied to build a repeatable tool around, so I'll keep handling those directly. Note:
the regular work that *is* higher-stakes (like replies that cite current policy) stays on my
roadmap — I just review and own every draft before it goes out.

## 2. What this costs me today

- **Time the in-scope work costs me today:** ~9.5 hrs / week
- **The program's shared aim:** ~8 hrs / week back for the work that needs a human
- *We're not guessing a per-task "after" here. Once these are built, a short follow-on check measures
  how much time I'm actually getting back.*

## 3. My roadmap — what I'll build (with the program's help)

### C1 · Customer inquiry drafting shortcut
- **Streamlines (the task):** Drafting first-pass replies to common customer questions, grounded in current reference material + CRM info
- **Category:** Writing & Communications
- **Type:** Shortcut/Skill
- **Costs me today:** 15×/wk × ~12 min = **~3 hrs / week**
- **Data handling:** Confidential — anonymize first (strip the customer's identifying details before drafting; personalize after)
- **⚑ Governance to work through:** replies pull in customer-specific details — worth setting up the anonymize-first flow with Dual Logic (and confirming what's safe to reference) so it stays well inside the data lines. High value; keeping it.
- **Needs:** the workspace connector (my inbox), a curated reference/FAQ folder to draw from
- **Who builds it:** Dual Logic-supported
- **Priority:** Quick win

### C2 · Weekly status report project
- **Streamlines (the task):** Assembling the recurring status report from the same sources each week
- **Category:** Working with Data
- **Type:** Project
- **Costs me today:** 1×/wk × ~2.5 hrs = **~2.5 hrs / week**
- **Data handling:** Confidential — anonymize first (aggregate numbers are fine; no customer-level PII in the prompt)
- **Needs:** the report template + where the source numbers live (a CRM export / the document store)
- **Who builds it:** Dual Logic-supported
- **Priority:** Bigger build

### C3 · Meeting prep + notes shortcut
- **Streamlines (the task):** Building the agenda/brief before the recurring client engagement meeting and turning the discussion into clear follow-ups after
- **Category:** Meetings
- **Type:** Shortcut/Skill
- **Costs me today:** 2×/wk × ~45 min = **~1.5 hrs / week**
- **Data handling:** Internal — go
- **Needs:** the workspace connector (calendar + the recurring agenda doc)
- **Who builds it:** I can self-serve (with a nudge)
- **Priority:** Quick win

### C4 · New-customer welcome comms
- **Streamlines (the task):** Personalizing the welcome + onboarding email sequence for each new customer, in my voice
- **Category:** Writing & Communications
- **Type:** Shortcut/Skill
- **Costs me today:** 8×/wk × ~20 min = **~2.5 hrs / week**
- **Data handling:** Confidential — anonymize first (use first name + tier only; no full record)
- **Needs:** the current welcome templates, my past sent examples for voice
- **Who builds it:** Dual Logic-supported
- **Priority:** Quick win

## 4. My first three moves (this week)

1. Stand up C1 (customer inquiry drafting) — the biggest weekly cost and the fastest to feel.
2. Set up the reference/FAQ folder C1 needs.
3. Try C3's meeting-prep move before my next client engagement meeting.

## 5. Where I'll need help / open questions

- For C1 and C4 — want to confirm the right way to anonymize customer details before drafting, so I'm well inside the data guidelines.
- Is the CRM export for C2 something I can pull myself, or do I need help getting to the source numbers?

---

*Next steps: keep this in your chat, and email a copy to [program intake email] so it joins the team
plan. Then set up a 1:1 with the Dual Logic team to walk through your first moves in detail. We build
and support from it — and we'll check back on the time it's actually saving.*
```
