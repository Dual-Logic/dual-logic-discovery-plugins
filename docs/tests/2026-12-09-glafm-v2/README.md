# Test v2: 30-minute cap, Adopt / Redesign / Compete, new visual (2026-12-09)

Same fictional organization and method as `../2026-12-08-glafm/`. The fact sheet gained Compete ideas,
away-from-desk teams and per-team AI use. Each simulated user was chatty on purpose, with long answers.
Minutes are estimated at 1 per question and answer, 2 for a long answer, and 2 for the draft review.

| Conversation | Questions | Estimated minutes | Dropped to fit |
|---|---|---|---|
| 1 Direction | 21 | ~26 | nothing |
| 2 Operating model | 21 | ~27 | nothing |
| 3 Work and time | 17 | ~30 (was 40–45 in v1, ~35 in a first v2 run) | member services exceptions; the already-rebuilt question; events area; the trace was asked as one answer |
| 4 People and AI | 18 | ~25 | staff concerns (past minute 20) |
| 5 Summary | 3 questions | builds summary, visual, deck | none |

## What changed in the skills

- **30 minutes at most.** Every conversation has a question budget and items marked *(if time)*.
  Those items drop after about minute 20, and a long answer counts as two minutes. The check before
  writing never brings a skipped item back.
- **Work and time reordered.** The hand-off list now starts by minute 18 and is never dropped. There
  are two areas at most and one trace, which becomes a single combined answer after minute 22.
- **Adopt, Redesign, Compete** (`docs/adopt-redesign-compete.md`):
  - The opening of each conversation names the three steps.
  - Direction asks for Compete ideas.
  - Operating model records teams that work mostly away from a desk, which sets the 50% bar.
  - Work and time tags every hand-off item.
  - People and AI asks for each team's share of regular AI use.
  - The summary places each area using the gates and tags the shortlist. The deck gets a stage
    slide, and the shortlist is grouped by step.
- **Visual.** It is now a fixed, polished template (`reference/operating-model-template.html`) and
  the summary fills in only its data. It shows:
  - headline figures and targets
  - each stage's volume, teams with headcount, systems, an AI-use bar and time sinks
  - opportunity tags colored by step
  - re-keying points
  - where each area stands on Adopt › Redesign › Compete
  - the shortlist and evidence labels

## Result

- **The summary placed areas by the gates:** eight areas in Adopt against their bar (70%, or 50% for
  Events), and certification and chapter boards Before Adopt. No area met the Redesign gate, and
  none was placed on Compete on an idea alone.
- **Shortlist:** two Adopt items, two Redesign items and one board-report Adopt item. Hours weren't
  added across items or converted to dollars.
- **The visual rendered cleanly from the template.** The page is long (about 2,000 px), so the deck
  shows a crop.

## Not yet checked

- Runs inside the real apps.
- The deck's visual polish: no renderer is available here. Fonts are at least 14pt and every slide has
  notes, both checked by script.
