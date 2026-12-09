# Test: discovery-setup on Claude (Team plan), 2026-12-08

**How it ran:** simulated. One agent followed `discovery-setup/SKILL.md` and `docs/platforms.md` as
the loaded skill, with no other context. The tester played the user. Not yet run inside claude.ai
with the skill uploaded.

**Sample organization (fictional):** Great Lakes Association of Facility Managers. Professional
association, about 55 staff, one Chicago office plus remote staff, 14 chapters in eight states, about
7,000 members. The user was the COO on a Claude Team plan, with Claude approved under the
association's AI guidelines (member personal data and board material excluded). The Director of
Member Services was to take conversation 3, and the IT manager possibly conversation 2. It feeds a
Dual Logic working session on Jan 22 and a board meeting on Mar 12. Five directors are doing the
leader interview.

## Result: pass, with three small fixes

- 9 user turns, about 10 minutes of answers. All four outputs were produced in the specified shape.
- **Claude steps matched `platforms.md`:** file creation setting, Skills upload, the owner toggle on
  Team, Projects › Create project, saving outputs by download and upload, .pptx plus an HTML visual.
- **It used the user's specifics without prompting:**
  - the AI policy's exclusions in the DATA block
  - the two colleagues' conversations
  - both dates
  - the five leader briefs
- **Good judgment calls:**
  - It noted that systems questions sit in conversation 2 (the user had said "IT manager for systems").
  - It flagged as an open item that conversation 3 had no owner outside member services.
  - It told the user that skills are per-account, so colleagues need them too.
- Project instructions came to about 2,700 characters, well under the 6,000 limit.

## Fixed after the test

1. **Paired questions.** Several turns asked two things at once, as Step 2's items are written. The
   skill now says each numbered item is one message, even when it asks two related things.
2. **Where the files come from.** The punch list assumed the user had the zips and guide files. It now
   says they come from the kit Dual Logic sent.
3. **Sharing with colleagues.** This is now a standard punch-list line, including the Claude skills
   note. Before, it appeared only because this user mentioned colleagues.

## Not tested yet

- A run inside claude.ai with the skill zips uploaded on a Team plan, including the owner toggle.
- Conversations 1–5 and the deck and visual output.
- ChatGPT, Gemini and Copilot.
