# Leadership Inventory

A short interview for each leader, and a way to combine their answers. Works for companies,
nonprofits, associations, public bodies and professional firms.

## leader-interview

Each leader runs it on their own, in Claude, ChatGPT, Gemini or Copilot. The short version takes about
5 minutes (three questions). The full version takes about 20. Both end with a one-page brief that the
leader reviews before sending:

1. What they're trying to achieve in the next 12 months, traced down to the weekly work behind it.
2. How their team actually uses AI: real examples, not impressions, and the people others can learn
   from.
3. Where work gets stuck, including work that people check again or redo.
4. What the team would do with a day a week back, and a ranked hand-off list of three pieces of work.
5. Readiness: whether the team has room for change, whether to set a clear direction or give people
   room, where leaders may differ, and concerns.

Claude: upload `leader-interview.zip` (Plugins › Add › Upload plugin) and say "Start my leader
interview". Other tools: paste the prompt you were sent into a new chat.

## combine-leader-briefs

For the person running the round. Add the briefs to a chat or project and say "Combine the leader
briefs". It produces a two-page leadership readout: shared aims, AI already working, where work gets
stuck across teams, merged hand-off ideas, readiness and where leaders differ. By default, it doesn't
say who said what.
If your organization is also running the Discovery Toolkit, add the readout to that project.

## Install in Claude Code or Cowork

```
/plugin install leadership-inventory --marketplace Dual-Logic/dual-logic-discovery-plugins
```
