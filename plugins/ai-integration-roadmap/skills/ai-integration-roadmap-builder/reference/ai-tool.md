# The AI tool: Claude

The roadmap builder reads this file first. It names the AI tool the person is using, its setup checks
for Stage 0, the features to coach on, and the build types the roadmap uses. This is the Claude
version. A package built for another AI tool carries that tool's version under this same name.

## Setup checks (Stage 0), in this order

1. **Best model.** This multi-step interview runs best on Claude's most capable model. If the model
   selector at the top of the chat isn't set to **Claude Opus**, ask them to switch before you go
   further (switching keeps this conversation). You can't change it for them — just prompt them.
2. **Workspace connector — required.** Their document/calendar/email connector (Microsoft 365 or
   Google Workspace). Verify it by doing a read. If it's off, walk them through it (Settings →
   Connectors → their workspace connector) and confirm by retrying the read.
3. **Other connectors.** If something they lean on has a Claude connector, check it the same way.
4. **Custom instructions + memory.** Ask them to confirm they set up their custom instructions in an
   earlier session and that memory is on.

## Features to coach on

- **Project:** a standing workspace with its own instructions and files, for a related set of
  recurring work.
- **Connector:** brings their files, workspace or another system into the chat.
- **Saved shortcut/skill:** a repeatable move they make often, saved so they can run it again.
- **Scheduled task:** a task Claude runs on its own, on a schedule.

## Build types for the roadmap's Type field

- `Shortcut/Skill` — a repeatable move they make often.
- `Project` — a workspace for a related set of recurring work. This is Claude's standing workspace.
- `Scheduled task` — a task Claude runs on its own, on a schedule.
