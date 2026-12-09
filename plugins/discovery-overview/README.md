# Discovery Overview

A self-serve AI discovery for your organization, run inside one project in your own AI tool. Four
short conversations capture where you're going, how the organization works, where time goes, and how
people use AI today. A final step turns them into an executive slide deck and a one-page picture of
how your organization works, with the strongest places to start marked on it.

Total time: about two hours, in five or six sittings. You can hand any conversation to the colleague
who knows that area best.

## Start here

1. **Run the setup.** Claude: install `discovery-setup` and say "Set up my discovery". Other tools:
   paste `00-setup-prompt.md` into a new chat. It asks about your tool and your organization, then
   gives you a punch list, step-by-step instructions, project instructions to paste in, and your first
   project file.
2. **Create the project** by following those steps.
3. **Run the conversations** inside the project, one per chat: "Start conversation 1: Direction",
   then 2 Operating model, 3 Work and time, 4 People and AI. Save each output to the project.
4. **Build the summary:** "Build the discovery summary".
5. **Share the results** with Dual Logic, or walk us through them on a follow-up call.

## What stays private

The conversations ask for organization-level facts and rough numbers only: no names or records of the
people you serve, no employee personal information, no deal, legal or board matters. Check that your
AI tool is approved for internal information before you start; the setup asks about this.

## Files

| File | Use |
|---|---|
| `discovery-*.zip` | Claude skills (Customize › Skills › Upload) |
| `00-setup-prompt.md` | Paste into a new chat to run the setup on any tool |
| `01` to `05-*-guide.md` | Add to your project on ChatGPT, Gemini or Copilot |
| `discovery-guides.md` | All five guides in one file, for projects with a small file limit |
| `platforms.md` | Platform steps; add it to the project too |

## Install in Claude Code or Cowork

```
/plugin install discovery-overview --marketplace Dual-Logic/dual-logic-discovery-plugins
```
