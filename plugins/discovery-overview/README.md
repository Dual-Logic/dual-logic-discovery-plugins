# Discovery Overview

A self-serve AI discovery for your organization. You run it inside one project in your own AI tool.
Four short conversations capture where you're going, how the organization works, where time goes, and
how people use AI today. A final summary turns them into an executive slide deck and a one-page
picture of how your organization works. The picture marks the strongest places to start.

Total time: about two hours, in five or six sittings. You can hand any conversation to the colleague
who knows that topic best.

## Start here

1. **Run the setup.** Claude: install `discovery-setup` and say "Set up my discovery". Other tools:
   paste `00-setup-prompt.md` into a new chat. It asks about your tool and your organization. Then it
   gives you a checklist, instructions in order, project instructions to paste in, and your first
   project file.
2. **Create the project** by following those steps.
3. **Run the conversations** inside the project, one per chat: "Start conversation 1: Direction",
   then 2 Operating model, 3 Work and time, 4 People and AI. Save each output to the project.
4. **Build the summary:** "Build the discovery summary".
5. **Share the results** with Dual Logic, or go through them with us on a follow-up call.

## What stays private

The conversations ask for organization-level facts and rough numbers only: no names or records of the
people you serve, no employee personal information, no deal, legal or board matters. Before you
start, check that your organization approves your AI tool for internal information. The setup asks
about this.

## Files

| File | Use |
|---|---|
| `discovery-overview-<platform>.zip` | The whole plugin in one file: Claude (Plugins › Add › Upload plugin), ChatGPT (Plugins › Add › Upload plugin archive), Copilot Cowork (Plugins › Cowork › Add › Upload) |
| `00-setup-prompt.md` | Paste into a new chat to run the setup on any tool |
| `01` to `05-*-guide.md` | Add to your project on ChatGPT, Gemini or Copilot |
| `platforms.md` | Instructions for each platform. Add it to the project too. |

## Install in Claude Code or Cowork

```
/plugin install discovery-overview --marketplace Dual-Logic/dual-logic-discovery-plugins
```
