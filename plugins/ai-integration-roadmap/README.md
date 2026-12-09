# AI Integration Roadmap

For staff, after the leader round. Each person runs a 45-minute working session in their AI tool and
leaves with a Personal AI Integration Roadmap: a short, prioritized list of what to build (saved
skills or shortcuts, projects, scheduled tasks) to take repetitive work off their week, with the first
three moves. It looks at their real calendar, email and documents through their workspace connector,
so the roadmap reflects how their time actually goes.

They keep the roadmap and send a copy to Dual Logic, who builds and supports from it. Clients on the
Dual Logic portal can save it there.

Claude: upload `ai-integration-roadmap-builder.zip` (Customize › Skills › Upload) and say "Build my AI
roadmap". Microsoft 365 Copilot: use the Copilot package. Any other tool: paste `fallback-prompt.md`.

## Source

This is the client-facing copy of the roadmap builder kept in Dual Logic's knowledge base
(`Knowledge-Base/knowledge-base/deliverables/ai-integration-roadmap-builder/`, copied at KB commit
8e8a218 on 2026-12-08). Make changes in the knowledge base first, then copy them here and bump the
version.

## Install in Claude Code or Cowork

```
/plugin install ai-integration-roadmap --marketplace Dual-Logic/dual-logic-discovery-plugins
```
