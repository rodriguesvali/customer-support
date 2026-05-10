# CustomerSupport

CustomerSupport is an example project configured for AAMAD: AI-Assisted Multi-Agent Application Development, adapted for Codex.

All generated project artifacts are maintained in en-US unless a later project decision changes the locale.

## Structure

- `AGENTS.md`: repository instructions and Codex-native AAMAD operating rules.
- `.codex/aamad/`: orchestrator, personas, prompts, workflow, delegation, rules, adapters, epics, and artifact templates.
- `project-context/1.define/`: market, requirements, architecture, assumptions, and open questions.
- `project-context/2.build/`: setup, frontend, backend, integration, and QA handoff artifacts.
- `project-context/3.deliver/`: release, deployment, and operations artifacts.
- `CHECKLIST.md`: phase checklist for Define, Build, and Deliver.

## How Codex Uses AAMAD

The main Codex agent orchestrates the work, keeps the user informed, edits the repository, and verifies the result. When the user explicitly asks for subagents or parallel agent work, Codex may delegate bounded tasks to explorer or worker subagents and then integrate the results.

## Workflow

1. Define the product and architecture context.
2. Build in scoped modules with clear ownership and handoff notes.
3. Deliver with verification, release readiness, and operational notes.
