# Product Requirements Document: CustomerSupport

## Goal

Create CustomerSupport as an example customer support workflow that uses three product-level agents to triage inquiries, search approved knowledge, and prepare complex cases for human review.

## Users

- Customers seeking help.
- Support agents reviewing conversations and escalations.
- Support managers monitoring unresolved or high-priority cases.

## Problem

Customer support teams need a structured first-response workflow that can answer common questions quickly while preserving a clear path to human review for complex or sensitive issues.

## Scope

- Define the initial product-level agents: Support Agent, Knowledge Base Agent, and Escalation Agent.
- Capture responsibilities, inputs, outputs, and routing rules in `project-context/1.define/agents.md`.
- Define the initial task workflow in `project-context/1.define/tasks.md`.
- Define the initial orchestration pattern in `project-context/1.define/orchestration.md`.
- Define the initial frontend integration flow in `project-context/1.define/frontend-integration.md`.
- Define the backend architecture in `project-context/1.define/backend-architecture.md`.
- Use Angular with PrimeNG for the frontend user interface.
- Use FastAPI with CrewAI for the backend Application Crew API.
- Persist MVP conversation and escalation data in PostgreSQL with SQLAlchemy and Alembic.
- Use the agent definitions as the basis for future workflow, architecture, and implementation work.

## Non-Goals

- Implementing runtime agent behavior.
- Connecting to an external knowledge base or ticketing system.
- Automating final resolution for escalated cases without human review.
- Streaming frontend responses.

## Functional Requirements

- The frontend must be implemented with Angular and PrimeNG.
- The frontend must send customer messages to the application through an API.
- The backend API must be implemented with FastAPI.
- The Application Crew must be implemented with CrewAI.
- The initial message endpoint must be `POST /api/messages`.
- The API must invoke the Application Crew to process each message.
- The API must return the Application Crew response to the frontend for display.
- The API must use synchronous request-response behavior for the MVP.
- The backend must persist conversations, messages, crew responses, knowledge references used, and escalation packets.
- The backend must use PostgreSQL for persistence.
- Database schema changes must be versioned with Alembic migrations.
- The MVP Knowledge Base Agent must use approved local Markdown files as its knowledge source.
- The system must use the Support Agent as the default entry point for customer inquiries.
- The system must use a Crew with Sequential + Hierarchical orchestration pattern.
- The Support Agent must act as coordinator for the customer inquiry workflow.
- The Support Agent must analyze each customer inquiry before selecting a response, knowledge lookup, or escalation path.
- The system must allow the Support Agent to route documentation-heavy issues to the Knowledge Base Agent.
- The Knowledge Base Agent must be able to work in parallel with Support Agent reasoning when knowledge lookup is needed.
- The Knowledge Base Agent must search approved documentation and FAQs when invoked.
- The system must allow the Support Agent to route complex, sensitive, unresolved, or high-risk issues to the Escalation Agent.
- The Escalation Agent must intervene when confidence is low or escalation criteria are met.
- The Knowledge Base Agent must return documentation references, a grounded draft answer, and a confidence indicator.
- The Support Agent must formulate the customer-facing response after inquiry analysis and any required knowledge lookup.
- The Escalation Agent must produce an escalation packet for human review.
- The system must preserve conversation context when routing between agents.

## Acceptance Criteria

- The frontend stack decision is documented as Angular with PrimeNG.
- The backend stack decision is documented as FastAPI with CrewAI.
- PostgreSQL persistence with SQLAlchemy and Alembic is documented.
- The MVP knowledge base source is documented as local Markdown files.
- The MVP response model is documented as synchronous request-response.
- The three requested product agents are documented with responsibilities, inputs, and outputs.
- The four requested tasks are documented with owners, inputs, outputs, and completion criteria.
- The selected Crew with Sequential + Hierarchical orchestration pattern is documented.
- The frontend integration flow is documented from message submission through API processing and frontend display.
- The default routing path starts with the Support Agent.
- Knowledge base lookup and human escalation paths are explicitly documented.
- Escalated issues require human review before final resolution.

## Success Metrics

## Constraints

- All project artifacts must be written in en-US unless explicitly changed.
- Product scope remains in Define phase; broad Build work requires approval.

## Risks

- Agent responsibilities may overlap unless routing rules stay explicit.
- Knowledge base answers may be unreliable without approved source boundaries.
- Escalation quality depends on preserving enough conversation context.

## Sources

- User-provided Step 1 agent list.
- User-provided Step 2 task list.
- User-provided Step 3 orchestration pattern.
- User-provided Step 4 frontend integration flow.
- User-provided frontend stack decision: PrimeNG.
- User-approved backend decisions: FastAPI, CrewAI, PostgreSQL, SQLAlchemy, Alembic, `POST /api/messages`, local Markdown knowledge base, synchronous request-response.

## Assumptions

- CustomerSupport will model a multi-agent customer support workflow.
- Escalations are prepared by an agent but reviewed by a human.
- FastAPI OpenAPI output will support frontend/API alignment.

## Open Questions

- Which customer channel should be modeled first?
- What escalation triggers should be mandatory?
