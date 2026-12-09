# The AI tool: Microsoft Copilot Cowork

The roadmap builder reads this file first. It names the AI tool the person is using, its setup checks
for Stage 0, the features to coach on, and the build types the roadmap uses. This is the Copilot
Cowork version.

## Setup checks (Stage 0), in this order

1. **Best model.** Cowork's model picker is in the chat input box and defaults to **Auto**. For this
   multi-step interview, ask them to pick the most capable model their organization offers there (for
   example Claude Opus, if it's listed), and to set the reasoning effort, in the dropdown next to the
   picker, to **High**. If they'd rather stay on Auto, that's fine. You can't change it for them — just
   prompt them.
2. **Workspace access — required.** Cowork already works with their Microsoft 365 email, calendar,
   files, and Teams chats and meetings; there's no connector to switch on. Verify it by doing a read of
   last week's calendar. If the read fails or returns nothing, ask whether their organization has
   limited what Cowork can reach, and carry on with self-report only if it can't be fixed now.
3. **Other systems.** If something they lean on sits outside Microsoft 365, ask whether their
   organization has added a plugin or connector for it in Cowork (Customize → Plugins), and check it
   the same way.
4. **Custom instructions.** Ask them to confirm they've added their custom instructions (Customize →
   Preferences). Reassure them it's fine if not.

## Features to coach on

- **Skill:** a repeatable move they make often. Cowork can build one from the chat ("help me create a
  skill"), or they add one from Customize → Skills. It's saved to their OneDrive.
- **Agent:** a standing helper with its own instructions and sources, for a related set of recurring
  work. This is the closest match to a Claude Project.
- **Notebook:** a place that gathers the files and notes for one topic or initiative, so they can come
  back to it with Copilot.
- **Scheduled task:** a prompt Cowork runs on its own, on a schedule. They manage these in the Schedule
  section of the session's side panel.
- **Work context:** with the / picker or Add attachments → Add work context, they can point Cowork at a
  specific file, person, email, Teams chat or meeting, or an earlier Cowork task.

## Build types for the roadmap's Type field

Copilot Cowork has no `Project`. Use these:

- `Skill` — a repeatable move they make often.
- `Agent` — a standing helper for a related set of recurring work. Use this where a Claude roadmap would
  say `Project`.
- `Notebook` — a gathered set of files and notes for one topic.
- `Scheduled task` — a task Cowork runs on its own, on a schedule.

The worked example in `reference/worked-example.md` was built in Claude. Where it says `Project`,
choose `Agent` or `Notebook` here.
