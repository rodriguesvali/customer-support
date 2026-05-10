# Solution Architecture Document: CustomerSupport

## Context

CustomerSupport will model a customer inquiry workflow with three product-level agents: Support Agent, Knowledge Base Agent, and Escalation Agent. The current phase defines responsibilities and routing before implementation architecture is selected.

## Architecture Overview

At the conceptual level, CustomerSupport uses a Crew with Sequential + Hierarchical orchestration. Customer inquiries enter through the Support Agent, which coordinates the workflow. The Support Agent analyzes the inquiry, requests parallel knowledge retrieval from the Knowledge Base Agent when needed, formulates a response, or prepares an escalation path through the Escalation Agent when confidence is low or human review is required.

Frontend integration follows a simple request-response path: the frontend sends a customer message to an API, the API invokes the Application Crew, and the API returns the processed response to the frontend for display.

The frontend stack is Angular with PrimeNG. PrimeNG should provide the main UI components for the customer support conversation experience.

The backend stack is FastAPI with CrewAI. PostgreSQL stores conversations, messages, crew outputs, knowledge references used in responses, and escalation packets. SQLAlchemy is used for database access and Alembic is used for schema versioning. The MVP knowledge base is a local Markdown corpus. The MVP API model is synchronous request-response.

## Components

- Angular PrimeNG Frontend: captures customer messages, submits them via API, and displays responses using PrimeNG UI components.
- FastAPI Backend API: validates requests, manages conversation context, invokes the Application Crew, persists workflow data, and returns responses.
- CrewAI Application Crew: product agent runtime boundary that coordinates Support Agent, Knowledge Base Agent, and Escalation Agent.
- PostgreSQL Database: persists conversations, messages, crew outputs, knowledge references, escalation packets, status, and priority.
- SQLAlchemy Data Access: maps backend domain models to PostgreSQL.
- Alembic Migrations: versions database schema changes.
- Local Markdown Knowledge Base: MVP source corpus for the Knowledge Base Agent.
- Support Agent: coordinator, initial intake, classification, first response, and routing.
- Knowledge Base Agent: conditional parallel documentation and FAQ retrieval with grounded answer drafts.
- Escalation Agent: confidence and risk intervention with escalation packet preparation for human review.
- Conversation Context: shared record of customer messages, agent actions, routing decisions, and unresolved questions.
- Human Reviewer: final review and resolution owner for escalated issues.

## Data Flow

1. Customer submits an inquiry in the frontend.
2. Frontend sends the customer message to `POST /api/messages`.
3. FastAPI validates the request, creates or loads conversation context, persists the customer message, and invokes the CrewAI Application Crew.
4. Task 1: Support Agent analyzes the customer inquiry and selects the next action.
5. Task 2: Knowledge Base Agent searches approved documentation when invoked and returns references, grounded answer notes, and confidence.
6. Task 3: Support Agent formulates the customer-facing response using analysis and knowledge base findings when available.
7. Task 4: Escalation Agent creates an escalation packet for a human reviewer when escalation is required.
8. FastAPI persists the crew result, knowledge references, and escalation packet when applicable.
9. FastAPI returns the crew result to the frontend.
10. Frontend displays the response, clarification prompt, escalation state, or error state.

## Orchestration Pattern

- Pattern: Crew with Sequential + Hierarchical orchestration.
- Coordinator: Support Agent.
- Conditional parallel worker: Knowledge Base Agent.
- Confidence and risk intervention: Escalation Agent.
- Escalation trigger: low confidence, unresolved issue, high-risk case, policy sensitivity, account-specific review, or missing approved documentation.

## Interfaces

- Frontend-to-API message submission.
- `POST /api/messages`.
- API-to-Application-Crew invocation.
- Application-Crew-to-API result.
- API-to-frontend response payload.
- Customer inquiry input.
- Agent-to-agent routing request.
- Knowledge base search interface.
- Escalation handoff interface for human review.
- SQLAlchemy repository/session interface.
- Alembic migration interface.
- Local Markdown knowledge base reader.

## Quality Attributes

## Security and Privacy

## Decisions

- Treat Support Agent, Knowledge Base Agent, and Escalation Agent as product-level agents, not AAMAD development personas.
- Treat the Step 2 task list as the initial conceptual workflow for the product.
- Use Crew with Sequential + Hierarchical orchestration for the initial product workflow.
- Use an API boundary between the frontend and the Application Crew.
- Use Angular with PrimeNG for the frontend.
- Use FastAPI for the backend API.
- Use CrewAI for the Application Crew runtime.
- Use PostgreSQL with SQLAlchemy for persistence.
- Use Alembic for database schema versioning.
- Use local Markdown files as the MVP knowledge base source.
- Use synchronous request-response for the MVP API behavior.
- Keep deployment decisions open until the Define phase clarifies constraints.

## Risks

- A long-running crew process may make the frontend feel unresponsive unless loading, timeout, or streaming behavior is defined.
- Without strict approved-source boundaries, knowledge retrieval could produce unsupported answers.
- Escalation handoffs may be incomplete if conversation context is not structured.
- Agent routing rules may need refinement once customer channels and issue categories are selected.
- Parallel knowledge lookup may introduce stale or conflicting context unless the Support Agent coordinates state explicitly.
- Database migrations can drift from models unless every schema change is captured in Alembic.
- A local Markdown knowledge base may be too limited for production-style retrieval, but is acceptable for MVP.

## Verification Strategy

- Review `project-context/1.define/agents.md` against PRD requirements.
- Review `project-context/1.define/tasks.md` against PRD requirements and SAD data flow.
- Review `project-context/1.define/orchestration.md` against orchestration requirements.
- Review `project-context/1.define/frontend-integration.md` against frontend/API integration requirements.
- Review `project-context/1.define/backend-architecture.md` against backend stack and persistence requirements.
- Confirm each routing path has a defined input, output, and owner before Build begins.

## Sources

- User-provided Step 1 agent list.
- User-provided Step 2 task list.
- User-provided Step 3 orchestration pattern.
- User-provided Step 4 frontend integration flow.
- User-provided frontend stack decision: PrimeNG.
- User-approved backend decisions: FastAPI, CrewAI, PostgreSQL, SQLAlchemy, Alembic, `POST /api/messages`, local Markdown knowledge base, synchronous request-response.

## Assumptions

- CrewAI will host the initial product crew workflow.
- The frontend invokes the Application Crew through a backend API rather than directly.
- PrimeNG implies Angular as the frontend framework for this project.
- Human review remains required for escalated cases.

## Open Questions

- What data model should represent conversation context and escalation packets?
- What confidence threshold should invoke the Escalation Agent?
