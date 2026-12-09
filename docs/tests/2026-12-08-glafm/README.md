# Test: full Discovery Overview run, plus setup on ChatGPT and Copilot (2026-12-08)

**Organization (fictional):** Great Lakes Association of Facility Managers. Facts are in
`persona-facts.md`; nothing here is a real client.

**How it ran:** simulated. Each conversation's facilitator followed its SKILL.md exactly, read only
the project files saved so far, and answered as a user drawing only on the fact sheet. Each user was
told to stress the skill (vague answers, off-topic tangents, naming members, asking for a
savings estimate or a maturity rating). The summary built a real .pptx and an HTML visual. Not yet
run inside claude.ai, ChatGPT or Copilot.

| Run | Turns | Result | Files |
|---|---|---|---|
| 1 Direction | 49 | Pass; 9 defects fixed | `transcripts/01-direction.md`, `project/01-direction.md` |
| 2 Operating model | 42 | Pass; 7 defects fixed | `transcripts/02-…`, `project/02-…` |
| 3 Work and time | 94 (about 40–45 min, over the 30 target) | Pass; 6 defects fixed | `transcripts/03-…`, `project/03-…` |
| 4 People and AI | 61 | Pass; 5 defects fixed | `transcripts/04-…`, `project/04-…` |
| 5 Summary | 3 questions | Pass; 6 defects fixed | `project/05-discovery-summary.md`, `output/` |
| Setup on ChatGPT Business | | Pass; fixes shared with Copilot | `transcripts/setup-chatgpt.md` |
| Setup on Copilot | | Pass after adding a license check | `transcripts/setup-copilot.md` |

## What held up

- No conversation estimated hours saved, scored maturity, or let a member name or performance remark
  into an output.
- Topics from other conversations were parked, never lost. Work already in motion (the AMS upgrade)
  was kept off the hand-off list.
- The traced task was sorted into the four kinds of work, and the user corrected one step each time.
- The summary refused to add hours across opportunities or convert them to dollars. Every slide title
  states a takeaway, and every number traces to a saved file.

## Fixed after the test

- **Shared conversation rules**, now identical in conversations 1–4:
  - a two-line opening
  - one question per message (a related pair is allowed)
  - a one-line notice when something is left out
  - "numbers are optional"
  - no ratings
  - several participants listed under "Completed by"
  - confirming the draft before the final version
  - one saving instruction that works on every tool
- **Data rule rewritten:** no names of outside people, nothing about what the board discussed (the
  work of preparing for the board is fine), describe documents instead of pasting them.
- **Work and time:**
  - shared volumes are no longer multiplied by headcount
  - ranges and seasonal work have rules
  - one traced task, plus a second only with time to spare
  - hand-off items that hit the limits in 01 or the AI guidance are flagged
- **Operating model:** steps are grouped into four to seven stages; one combined question per stage;
  partners included in the check-back; friction separated from parked items.
- **Summary:**
  - figures are checked across files, and conflicts go to open questions
  - the "ready" score is renamed "reachable"
  - tie-breaks are defined
  - placement on the visual is defined for teams that aren't stages
  - planned-but-missing leader briefs are handled
- **Setup:**
  - Copilot license check (Notebooks need Microsoft 365 Copilot)
  - exact guide file names
  - Copilot Pages named after the file
  - steps for sharing with colleagues
  - a check that Copilot instructions aren't cut off
  - native ChatGPT and Copilot plugins replace guide files where they're installed

## Input quality issues the summary caught (now prevented)

- Seasonal hours shown as a monthly figure, and a range whose top end exceeded the team's hours.
- A member count that didn't match the groups in 02, and a baseline 02 called untrusted.
