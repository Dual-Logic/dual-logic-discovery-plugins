# Dual Logic discovery plugins

Client-facing, self-serve tools that prospects and clients run in their own AI tool before or during a
discovery with Dual Logic. Kept apart from `dual-logic-plugins`, which holds plugins Dual Logic runs
internally.

| Plugin | Skills | Who runs it |
|---|---|---|
| **Discovery Overview** (`plugins/discovery-overview`) | `discovery-setup`, `discovery-direction`, `discovery-operating-model`, `discovery-work`, `discovery-people-and-ai`, `discovery-synthesis` | The sponsor or coordinator, for the whole organization |
| **Leadership Inventory** (`plugins/leadership-inventory`) | `leader-interview`, `combine-leader-briefs` | Each leader; the coordinator combines |
| **AI Integration Roadmap** (`plugins/ai-integration-roadmap`) | `ai-integration-roadmap-builder` | Each staff member, after the leader round |

All three install natively on Claude, ChatGPT and Microsoft 365 Copilot (the roadmap builder: Claude
and Copilot), and run anywhere else from paste-in prompts and guide files. Downloads for each platform:
https://github.com/Dual-Logic/dual-logic-discovery-plugins/releases/latest. Install steps:
`docs/install.md`. If a download does not work for you, contact Dual Logic and we send an export of the
plugin for your platform. Platform steps for running the discovery: `docs/platforms.md`.

## The frame: Adopt, Redesign, Compete

The whole kit is organized around Dual Logic's three steps (`docs/adopt-redesign-compete.md`):
Adopt (people use AI in today's work), Redesign (core processes rebuilt around AI) and Compete (AI
changes what the organization offers or how it wins). The conversations gather the evidence for each
step, and the summary places every area on the path and tags every opportunity. Each conversation is
capped at 30 minutes.

## How Discovery Overview fits together

```
discovery-setup (any chat)  ->  creates the project + instructions + 00-organization-profile.md
   1 Direction        -> 01-direction.md
   2 Operating model  -> 02-operating-model.md
   3 Work and time    -> 03-work-and-time.md
   4 People and AI    -> 04-people-and-ai.md
   (+ leader interview briefs or leadership-readout.md, optional)
discovery-synthesis -> 05-discovery-summary.md + executive deck + operating model visual
```

Each topic lives in exactly one conversation:

| Topic | Conversation |
|---|---|
| Goals, targets, what grows with the business, capacity limits, value leaks, decisions, in-flight projects, appetite, accountability | 1 Direction |
| Who you serve, what you deliver, how money comes in, stages of the work, teams, partners, systems, where data lives, re-keying, untrusted data, structural change | 2 Operating model |
| Recurring work and its cost, stuck work, re-checks, patch spreadsheets, exceptions, unowned work, one traced task with each step sorted, time back, hand-off list | 3 Work and time |
| AI tools and access, real use and things built, champions, training, rules and who decides, path for home-built tools, concerns, capacity, help wanted | 4 People and AI |
| Scored shortlist, summary, deck, operating model visual | 5 Summary |

## Build a client kit

```sh
python3 scripts/build.py --out ~/Downloads/<org>-discovery-kit \
  --organization "<Org>" --description "<one or two sentences>" \
  --event "<the working session on <date>>" --return-path "<who receives briefs>" \
  --due-date "<date>" --in-flight "<projects already under way>"
```

It writes native packages for Claude (skill zips), ChatGPT (a skills-only plugin zip per plugin, plus
single-skill zips) and Microsoft 365 Copilot (an app package per plugin, plus single-skill zips), and
paste-in prompts and guide files for any other tool. The fields fill the leader interview only;
Discovery Overview asks for everything in `discovery-setup`. Install steps for each tool:
`docs/install.md`. `dist/` is gitignored.

## Keep in step

- Each `SKILL.md` is the source. The guide files are generated from it.
- The roadmap builder's source is the knowledge base; copy changes here (see its README).
- `plugins/leadership-inventory/leader-interview-prompt.md` is a hand-written short version of the
  leader interview. Change both together.
- Re-check `docs/platforms.md` each quarter; the items marked **verify** first.

## Where it came from

- Leader interview: the leadership input and AI baseline interviews Dual Logic ran with clients in
  2026, made client-agnostic and sector-neutral. (Client names stay out of this repo; the lineage is
  recorded in GTM.)
- Discovery Overview: Dual Logic's discovery method (working draft in GTM,
  `03-content/frameworks/discovery-toolkit/`).
