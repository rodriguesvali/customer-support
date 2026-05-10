# Context Summary

## Approved Scope

- Project name: CustomerSupport.
- Current state: AAMAD/Codex bootstrap plus initial product-level agent definitions.
- Initial product agents: Support Agent, Knowledge Base Agent, and Escalation Agent.
- Initial product tasks: Analyze Customer Inquiry, Search Knowledge Base, Formulate Response, and Escalate If Needed.
- Initial orchestration pattern: Crew with Sequential + Hierarchical coordination.
- Initial frontend integration: frontend sends a customer message via API, the Application Crew processes it, and the response returns to the frontend for display.
- Frontend stack: Angular with PrimeNG.
- Backend stack: FastAPI with CrewAI.
- Persistence: PostgreSQL with SQLAlchemy and Alembic migrations.
- Initial API endpoint: `POST /api/messages`.
- MVP knowledge base: local Markdown files.
- MVP response behavior: synchronous request-response.

## Key Decisions

- Use AAMAD Define-Build-Deliver artifacts in `project-context/`.
- Use Codex-native orchestration in `.codex/aamad/`.
- Use en-US for all generated project artifacts, prompts, handoffs, and documentation unless explicitly changed.
- Use an API boundary between the frontend and Application Crew.
- Use Angular with PrimeNG for the frontend.
- Use FastAPI for the backend API.
- Use CrewAI for the Application Crew runtime.
- Use PostgreSQL, SQLAlchemy, and Alembic for persistence and database versioning.
- Use local Markdown files for the MVP knowledge base.
- Use synchronous request-response for the MVP API interaction.
- Use Support Agent as the product workflow coordinator.
- Use Knowledge Base Agent as conditional parallel support when documentation lookup is needed.
- Use Escalation Agent for low-confidence, high-risk, unresolved, or human-review cases.

## Constraints

- Frontend stack is selected as Angular with PrimeNG.
- Backend stack is selected as FastAPI with CrewAI.
- Persistence is selected as PostgreSQL with SQLAlchemy and Alembic.
- Deployment target is still open.

## Acceptance Criteria

- Bootstrap creates the AAMAD orchestration files, persona contracts, templates, checklist, and project context structure.
- Frontend stack decision is documented as Angular with PrimeNG.
- Backend stack decision is documented as FastAPI with CrewAI.
- Persistence and database versioning decisions are documented.
- Step 1 defines product-level agents with responsibilities, inputs, outputs, and routing rules.
- Step 2 defines product tasks with owners, inputs, outputs, and completion criteria.
- Step 3 defines Crew with Sequential + Hierarchical orchestration, including coordinator, parallel support, and escalation intervention roles.
- Step 4 defines frontend-to-API-to-Application-Crew integration and response display.

## Open Questions

- What deployment target, if any, should the example assume?
- Which customer channel should be modeled first?
- What escalation triggers should be mandatory?
- What confidence threshold should trigger escalation instead of direct response?
- What fields must be included in the escalation packet?
- What event or state model should represent sequential and parallel orchestration steps?

## Handoff Notes

- Next recommended phase: continue Define by refining customer channels, knowledge base source, escalation criteria, and acceptance criteria.
