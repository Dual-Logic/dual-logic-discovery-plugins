# Leadership Inventory

A short interview for each leader, and a way to combine their answers. Works for companies,
nonprofits, associations, public bodies and professional firms.

## leader-interview

Each leader runs it on their own, in Claude, ChatGPT, Gemini or Copilot. The short version takes about
5 minutes (three questions); the full version about 20. Both end with a one-page brief the leader
reviews before sending:

1. What they're trying to achieve in the next 12 months, traced down to the weekly work behind it.
2. How AI is actually used in their area: real examples, not impressions, and likely champions.
3. Where work gets stuck, including work that gets re-checked or redone.
4. What the team would do with a day a week back, and three pieces of work to hand off first.
5. Readiness: room to change, direction or room, where leaders may differ, concerns.

Claude: upload `leader-interview.zip` (Customize › Skills › Upload) and say "Start my leader
interview". Other tools: paste the prompt you were sent into a new chat.

## combine-leader-briefs

For the person running the round. Add the briefs to a chat or project and say "Combine the leader
briefs". It produces a two-page leadership readout: shared aims, AI already working, where work gets
stuck across teams, merged hand-off ideas, readiness and where leaders differ. Unattributed by default.
If your organization is also running Discovery Overview, add the readout to that project.

## Install in Claude Code or Cowork

```
/plugin install leadership-inventory --marketplace Dual-Logic/dual-logic-discovery-plugins
```
