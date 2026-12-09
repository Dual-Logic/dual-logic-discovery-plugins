# Personal AI Integration Roadmap — Schema, Template & Worked Example

Owner: Dual Logic · For: the roadmap-building working session · Status: **v2 — the canonical output format**

> **What this file is.** The single source of truth for the roadmap output. It serves three consumers
> at once:
> 1. **The Roadmap-Builder Skill** generates its final output in this exact shape (Part A), using the
>    field rules and controlled vocabularies (Part C).
> 2. **The participant** keeps this as their plan and emails us a copy.
> 3. **The Team AI Streamlining Burndown** lifts each component block into one row — which is why the
>    field labels and vocabularies are fixed.
>
> Keep it human-readable first. The structure exists so every roadmap aggregates cleanly, but a
> participant should read theirs and simply understand it.

> **Three design commitments (v2) — read these before editing anything below.**
> 1. **Working principles are the spine.** The organization's own AI philosophy (set with its
>    leadership) — *AI assists, it doesn't replace judgment · you own every output you submit · AI
>    should save time without creating rework for others · review and validate before sharing* — is
>    stated at the top of every roadmap and is what makes commitment #3 safe.
> 2. **We capture today's cost, we do not forecast an "after."** Each component records the **real,
>    knowable** current time it costs — never a made-up target or "saves ~X." How much time we actually
>    get back is measured later, in a short **follow-on assessment** once components are built. (See
>    Part C and Open items.)
> 3. **Inclusion is about regularity, not stakes.** Anything a person does with genuine
>    regularity/frequency is a candidate — *including* high-stakes judgment work, because the working
>    principles keep the human in the loop and accountable. The **only** real reason to leave something
>    off is that it's too one-off or too varied to build a repeatable tool around.

---

## Part A — The roadmap template (what the skill outputs)

This is the format the builder produces at the end of the interview. Everything in `[brackets]` is filled
in live. Component blocks repeat as needed (most people land on 3–6).

```markdown
# My Personal AI Integration Roadmap

**Name:** [Full name]
**Role:** [Title]
**Team / function:** [one of the organization's functions — customize this list per engagement; e.g.
Operations · Client / Member Services · Marketing & Communications · Business Development ·
Finance & Administration · Programs / Delivery]
**Date:** [YYYY-MM-DD]
**AI tool setup:** [AI tool] · Custom instructions [on / not confirmed] · Workspace connector [connected / not connected]
**Built with:** [Roadmap-Builder skill / fallback prompt]

---

## How I'll work with AI

- AI assists — it doesn't replace my judgment. I decide.
- I own everything I send or submit, whether or not AI helped write it.
- It should save time for me *and* the people downstream — not hand someone else cleanup.
- I review and check anything before it goes out.

## 1. My week — the work that repeats

The work I do with real regularity — that's what we can build repeatable AI support around. (Not
everything I do, and not only the easy stuff — the regular, higher-stakes work counts too.)

| What I do regularly | Roughly / week | Why it's a candidate |
|---|---|---|
| [task-area] | [~X hrs] | [frequent · effort-intensive · high-stakes · data-rich — one or more] |
| [task-area] | [~X hrs] | [...] |

*Not on the roadmap (and why):* [the work that's genuinely one-off or varies too much to build a
repeatable tool around — that's the real reason to leave something off. Regular high-stakes work is
*not* left off; it belongs here, with me reviewing and owning every result.]

## 2. What this costs me today

- **Time the in-scope work costs me today:** ~[X] hrs / week  ← real, summed from the tasks above
- **The program's shared aim:** ~8 hrs / week back for the work that needs a human
- *We're not guessing a per-task "after" here. Once these are built, a short follow-on check measures
  how much time we're actually getting back.*

## 3. My roadmap — what I'll build (with the program's help)

Each item below is one thing to build. They're ordered so I can start with a quick win.

### C1 · [Component name]
- **Streamlines (the task):** [the workflow this speeds up, described plainly]
- **Category:** [Working with Data · Research & Synthesis · Meetings · Writing & Communications · Process / Workflow Automation · Other]
- **Type:** [one of the build types in `reference/ai-tool.md`, e.g. Shortcut/Skill — a repeatable move I make often]
- **Costs me today:** [frequency] × [~duration] = **~[current hrs] / week**
- **Data handling:** [Public/Internal — go · Confidential — anonymize first · Restricted — keep out]
- **⚑ Governance to work through** *(include only if needed):* [high value, but has a data/governance consideration — what to resolve, and the likely path: redact/anonymize · a different source · an enterprise tool cleared for confidential material]
- **Needs:** [what it depends on — the workspace connector, a specific doc/folder, a data source]
- **Who builds it:** [I can self-serve · Dual Logic-supported]
- **Priority:** [Quick win · Bigger build]

### C2 · [Component name]
[…same fields…]

## 4. My first three moves (this week)

1. [the very first thing — usually stand up C1]
2. [second]
3. [third]

## 5. Where I'll need help / open questions

- [anything I'm unsure about — including any "is this data OK to use?" question, which we want to hear]

---

*Next steps: keep this in your chat, and email a copy to [program intake email] so it joins the team
plan. Then set up a 1:1 with the Dual Logic team to walk through your first moves in detail — ask in
your roadmap email, or grab an office-hours slot. We build and support from it — and we'll check back on
the time it's actually saving.*
```

---

## Part B — Worked example (fills the template with a realistic role)

This is the "what good looks like" sample for the session deck and the project kit. It uses a
**generic-but-real role — a Client Services Specialist — not a real person's live initiative**
(per the no-real-attendee-on-screen rule).

```markdown
# My Personal AI Integration Roadmap

**Name:** Jordan Ellis (example)
**Role:** Client Services Specialist
**Team / function:** Client / Member Services
**Date:** 2026-07-21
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
```

---

## Part C — Field reference & controlled vocabularies (for the skill and for aggregation)

The skill does the structuring — the participant talks in plain terms; the skill assigns the category,
computes the current-time math, and writes the blocks. These rules keep every roadmap aggregatable.

The week breakdown behind Section 1 comes from the skill's **deep, multi-surface analysis** (calendar ·
communications · documents, each scanned independently across ~2 weeks), **confirmed with the
participant** before anything is prioritized — so the numbers are evidence-based, not just recalled.

### Field-by-field

| Field | Rule |
|---|---|
| **Team / function** | Exactly one from the vocab below. Aggregation key — roll up the burndown by team. |
| **Task** | The workflow, described *independent of the solution*. "Answering customer inquiries," not "an inquiry bot." |
| **Category** | Exactly one from the vocab below. Aggregation key — dedupe/roll up across people. |
| **Type** | `Shortcut/Skill` (a repeatable move done regularly), `Project` (a workspace holding the standing context for a related set of recurring work / an initiative), or `Scheduled task` (a task the AI tool runs on its own, on a schedule). Only the types the person's AI tool has. |
| **Frequency × Duration** | Capture both. Frequency in per-day/week/month; duration per occurrence. |
| **Current time / week** | Computed: frequency × duration, normalized to hrs/week. The **real** "cost today" number the burndown sums per person. This is the one time figure the roadmap asserts. |
| **Data handling** | Exactly one from the vocab below (the program's data-handling model). Classifies the data; it does **not** decide whether the task makes the list. |
| **⚑ Governance to work through** | Optional. Present only when a candidate is valuable *and* has a data/governance consideration to resolve — a "keep it, work through it together" flag, never a demotion. Names what to resolve and the likely path (redact/anonymize · a different source · an enterprise tool cleared for confidential material). Aggregation signal — the burndown surfaces all flagged items as a set to design around. |
| **Needs** | Concrete dependencies — connectors, docs, data sources. Tells us what to provision. |
| **Who builds it** | `I can self-serve` or `Dual Logic-supported`. |
| **Priority** | `Quick win` (fast, high felt-value) or `Bigger build`. |

**No forecast fields.** The roadmap does **not** carry a "target time," "after," or "saves ~X" figure.
Those are not knowable at roadmap time and inventing them sets a false baseline. Realized time-back is
a **measured** value, captured in the follow-on assessment (below) and written into the burndown —
never guessed here.

### Inclusion test (what the skill applies when deciding whether a task earns a component)

- **In scope:** any task/initiative done with real regularity or frequency — routine *or* high-stakes,
  low-data *or* data-rich. Regularity is what lets us build something repeatable.
  - A **repeatable move** done often → a **Shortcut/Skill**.
  - A **related set of recurring work** around an initiative or project → a **Project** (the standing
    workspace/context for it).
- **Out of scope (the only real reason to leave something off):** work that is genuinely one-off, or
  varies so much case-to-case that there's no consistent shape to design a tool around.
- **Not an exclusion reason:** high stakes, or the fact that data is sensitive or hard to reach.
  High-stakes recurring work is exactly where AI + the person's judgment pays off — kept safe by the
  working principles (human decides, human owns, review before sharing). Sensitive or hard-to-reach
  data is handled by the **Data handling** field plus a **⚑ Governance to work through** flag — we keep
  the task and rework *how* it's executed (redact/anonymize, a different source, or an enterprise tool
  cleared for confidential material), never drop it. Priority is set from frequency, effort, and value
  — not from data sensitivity.

### Controlled vocabularies

- **Team / function:** customize this list to the organization's own functions/departments. An
  illustrative set: `Operations` · `Client / Member Services` · `Marketing & Communications` ·
  `Business Development` · `Finance & Administration` · `Programs / Delivery`
- **Task category:** `Working with Data` · `Research & Synthesis` · `Meetings` ·
  `Writing & Communications` · `Process / Workflow Automation` · `Other`
  *(a general-purpose task taxonomy people can recognize)*
- **Type:** each AI tool has its own set, listed in `reference/ai-tool.md`. Claude: `Shortcut/Skill` · `Project` · `Scheduled task`. Copilot Cowork: `Skill` · `Agent` · `Notebook` · `Scheduled task` (no `Project`)
- **Data handling** (the program's data-handling model — AI-only classification):
  `Public/Internal — go` · `Confidential — anonymize first` · `Restricted — keep out`
- **Who builds it:** `I can self-serve` · `Dual Logic-supported`
- **Priority:** `Quick win` · `Bigger build`

### How each component maps to a Team Burndown row

One component block → one granular-roster row. Direct column mapping:

`Person` ← Name · `Team` ← Team/function · `Task` ← Streamlines · `Category` ← Category ·
`Type` ← Type · `Current hrs/wk` ← Costs me today · `Sensitivity` ← Data handling ·
`Governance flag` ← ⚑ Governance to work through *(blank if none)* · `Needs` ← Needs ·
`Build owner` ← Who builds it · `Priority` ← Priority · `Status` ← *(we set: not-started / building /
shipped)* · `Measured saved hrs/wk` ← *(blank at roadmap time — filled in the follow-on assessment)*.

Rollup then groups granular rows by **Category + normalized Task** to find build-once/deploy-to-many
components. This is why Task is described independent of the solution and Category is a fixed vocab —
so "Answering customer inquiries" (Client Services) and "Drafting customer replies" (another role) land
in the same **Writing & Communications** cluster and get counted together. The burndown sums
**Current hrs/wk** to size the opportunity; the **`Governance flag`** column gives a cross-org view of
the high-value work with governance to design around (so we solve it once, not many times over); the
**Measured saved hrs/wk** column stays empty until the follow-on assessment fills it.

---

## The follow-on assessment (how "time back" actually gets measured)

Because the roadmap deliberately does not forecast an "after," the program measures streamlining
*after the fact*:

- **What it measures:** which components each person actually built and shipped, and — for those in
  regular use — the real time they're now saving vs. the `Current hrs/wk` baseline captured here.
- **Where it's recorded:** the burndown's `Status` and `Measured saved hrs/wk` columns.
- **When:** a short check some weeks after the session, once people have had time to build and use
  their first components (exact cadence TBD — see Open items).

The roadmap gives us the baseline and the build list; the follow-on assessment gives us the result.

---

## Part D — Field-to-portal mapping (the save step)

Used by Stage 7 of the skill when the Dual Logic Platform connector is available. Each roadmap field maps to
one input of the connector's `submit_roadmap` tool. The portal stores codes, not the template's labels.

| Roadmap field | `submit_roadmap` input | Stored value |
|---|---|---|
| Role, Team / function | `role`, `team` | Text as written |
| Built with says partial | `partial` | `true`; otherwise `false` |
| Section 1 line: the task | `tasks[].text` | Text as written |
| Section 1 line: hours | `tasks[].hours_per_week`, `tasks[].cost_basis` | Number; the "frequency × duration" text |
| Component name | `items[].name` | Text as written |
| Streamlines | `items[].streamlines` | Text as written |
| Category | `items[].category` | One of the six labels in Part C, exactly |
| Type | `items[].build_type` | `Shortcut/Skill` or `Skill` is `skill`; `Project` is `project`; `Agent` is `agent`; `Notebook` is `notebook`; `Scheduled task` is `scheduled_task`. Only a type the build's platform has, from `get_my_roadmap`'s reference list |
| (the AI tool in use) | `items[].platform` | Left out: the connector records the AI tool the person is using. Set only when they name another tool for that build |
| Data handling | `items[].data_handling` | `Public/Internal — go` is `public_internal`; `Confidential — anonymize first` is `confidential`; `Restricted — keep out` is `restricted` |
| Who builds it | `items[].builder` | `I can self-serve` is `self`; `Dual Logic-supported` is `dual_logic_supported` |
| Priority | `items[].priority` | `Quick win` is `quick_win`; `Bigger build` is `bigger_build` |
| Needs | `items[].needs` | Text as written |
| ⚑ Governance to work through | `items[].governance_note` | Text as written; left out when the line is absent |
| The task the component streamlines | `items[].task_ref` | Position, from 0, of that task in `tasks` |
| The whole roadmap | `roadmap_markdown` | The Markdown exactly as the person confirmed it |

Text fields hold nothing above the Internal tier. The connector refuses email addresses, phone numbers,
long numbers and key-like strings.

---

## Open items this schema depends on

- **Intake email address** — roadmaps are emailed to the program intake address the Dual Logic team
  provides (wired into the template footer, the skill, and the fallback prompt as `[program intake
  email]`).
- **Final session title** — the roadmap heading uses "Personal AI Integration Roadmap"; align with the
  locked staff-facing session title.
- **Follow-on assessment cadence + owner** — decide when the post-session measurement runs (e.g.,
  ~30/60 days out) and who runs it. Not needed for the session itself, but it's the mechanism that
  closes the loop on the ~8-hours-back promise.
