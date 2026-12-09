# AI Integration Roadmap

For staff, after the leader round. Each person has a 45-minute conversation in their AI tool and
leaves with a Personal AI Integration Roadmap. The roadmap is a short, ranked list of what to build
(saved skills or shortcuts, projects, scheduled tasks) to take repetitive work off their week. It
includes their first three actions. The conversation looks at their real calendar, email and
documents through their workspace connector (the link between the AI tool and their work account). So
the roadmap shows how their time actually goes.

They keep the roadmap and send a copy to Dual Logic. Dual Logic uses it to build and support the work.
Clients on the Dual Logic portal can save it there.

Claude: upload `ai-integration-roadmap-builder.zip` (Plugins › Add › Upload plugin) and say "Build my AI
roadmap". Microsoft 365 Copilot: use the Copilot package. Any other tool: paste `fallback-prompt.md`.

## Source

This is the client-facing copy of the roadmap builder kept in Dual Logic's knowledge base
(`Knowledge-Base/knowledge-base/deliverables/ai-integration-roadmap-builder/`, copied at KB commit
8e8a218 on 2026-12-08). Make changes in the knowledge base first, then copy them here and raise the
version number.

## Install in Claude Code or Cowork

```
/plugin install ai-integration-roadmap --marketplace Dual-Logic/dual-logic-discovery-plugins
```
