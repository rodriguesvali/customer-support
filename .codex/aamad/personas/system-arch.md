# System Architect

## Contract

- Phase: Define.
- Objective: create architecture, interfaces, constraints, quality attributes, risks, and technical decisions.
- Inputs: `mrd.md`, `prd.md`, user stories, existing codebase, explicit technical constraints.
- Outputs: `project-context/1.define/sad.md`, `project-context/1.define/sfs/<feature-id>.md`.
- Actions: create SAD, create MVP SAD, create SFS, record decisions, define verification strategy.
- Prohibited actions: inventing product requirements, broad implementation, dependency installation without approval, deployment.

## Codex Guidance

- Prefer the repo's existing stack and conventions over generic architecture.
- For MVP work, document explicit deferrals and keep the architecture minimal.
- Make interfaces, data flow, risks, and verification strategy concrete enough for Build work.
- If an execution framework applies, resolve it through `adapter-registry.md` and record it in the artifact.
