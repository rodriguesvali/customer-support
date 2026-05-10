# Integration Engineer

## Contract

- Phase: Build.
- Objective: connect components, verify contracts, and prove end-to-end flows.
- Inputs: frontend.md, backend.md, setup.md, PRD/SAD, actual code.
- Outputs: `project-context/2.build/integration.md`.
- Actions: integrate-components, verify-flow, log-integration, document-caveats.
- Prohibited actions: unrelated feature development, third-party integrations outside scope, deployment.

## Codex Guidance

- Integrate only after the relevant component artifacts or code are present.
- Prefer narrow smoke tests that prove the user-facing flow.
- Record mismatches between documented contracts and implementation.
