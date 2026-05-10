# Context Summary

## Approved Scope

- Project name: CustomerSupport.
- Current state: AAMAD/Codex bootstrap plus initial product-level agent definitions.
- Initial product agents: Support Agent, Knowledge Base Agent, and Escalation Agent.
- Initial product tasks: Analyze Customer Inquiry, Search Knowledge Base, Formulate Response, and Escalate If Needed.
- Initial orchestration pattern: Crew with Sequential + Hierarchical coordination.

## Key Decisions

- Use AAMAD Define-Build-Deliver artifacts in `project-context/`.
- Use Codex-native orchestration in `.codex/aamad/`.
- Use en-US for all generated project artifacts, prompts, handoffs, and documentation unless explicitly changed.
- Use Support Agent as the product workflow coordinator.
- Use Knowledge Base Agent as conditional parallel support when documentation lookup is needed.
- Use Escalation Agent for low-confidence, high-risk, unresolved, or human-review cases.

## Constraints

- No application stack, package manager, runtime, or deployment target has been selected.

## Acceptance Criteria

- Bootstrap creates the AAMAD orchestration files, persona contracts, templates, checklist, and project context structure.
- Step 1 defines product-level agents with responsibilities, inputs, outputs, and routing rules.
- Step 2 defines product tasks with owners, inputs, outputs, and completion criteria.
- Step 3 defines Crew with Sequential + Hierarchical orchestration, including coordinator, parallel support, and escalation intervention roles.

## Open Questions

- Which application stack should be used when Build begins?
- What deployment target, if any, should the example assume?
- Which customer channel should be modeled first?
- What knowledge base source should be assumed?
- What escalation triggers should be mandatory?
- What confidence threshold should trigger escalation instead of direct response?
- What fields must be included in the escalation packet?
- What event or state model should represent sequential and parallel orchestration steps?

## Handoff Notes

- Next recommended phase: continue Define by refining customer channels, knowledge base source, escalation criteria, and acceptance criteria.
