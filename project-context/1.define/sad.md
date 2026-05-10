# Solution Architecture Document: CustomerSupport

## Context

CustomerSupport will model a customer inquiry workflow with three product-level agents: Support Agent, Knowledge Base Agent, and Escalation Agent. The current phase defines responsibilities and routing before implementation architecture is selected.

## Architecture Overview

At the conceptual level, CustomerSupport uses a Crew with Sequential + Hierarchical orchestration. Customer inquiries enter through the Support Agent, which coordinates the workflow. The Support Agent analyzes the inquiry, requests parallel knowledge retrieval from the Knowledge Base Agent when needed, formulates a response, or prepares an escalation path through the Escalation Agent when confidence is low or human review is required.

Frontend integration follows a simple request-response path: the frontend sends a customer message to an API, the API invokes the Application Crew, and the API returns the processed response to the frontend for display.

The frontend stack is Angular with PrimeNG. PrimeNG should provide the main UI components for the customer support conversation experience.

## Components

- Angular PrimeNG Frontend: captures customer messages, submits them via API, and displays responses using PrimeNG UI components.
- Backend API: validates requests, manages conversation context, invokes the Application Crew, and returns responses.
- Application Crew: product agent runtime boundary that coordinates Support Agent, Knowledge Base Agent, and Escalation Agent.
- Support Agent: coordinator, initial intake, classification, first response, and routing.
- Knowledge Base Agent: conditional parallel documentation and FAQ retrieval with grounded answer drafts.
- Escalation Agent: confidence and risk intervention with escalation packet preparation for human review.
- Conversation Context: shared record of customer messages, agent actions, routing decisions, and unresolved questions.
- Human Reviewer: final review and resolution owner for escalated issues.

## Data Flow

1. Customer submits an inquiry in the frontend.
2. Frontend sends the customer message to the backend API.
3. Backend API validates the request and invokes the Application Crew.
4. Task 1: Support Agent analyzes the customer inquiry and selects the next action.
5. Task 2: Knowledge Base Agent searches approved documentation when invoked and returns references, grounded answer notes, and confidence.
6. Task 3: Support Agent formulates the customer-facing response using analysis and knowledge base findings when available.
7. Task 4: Escalation Agent creates an escalation packet for a human reviewer when escalation is required.
8. Backend API returns the crew result to the frontend.
9. Frontend displays the response, clarification prompt, escalation state, or error state.

## Orchestration Pattern

- Pattern: Crew with Sequential + Hierarchical orchestration.
- Coordinator: Support Agent.
- Conditional parallel worker: Knowledge Base Agent.
- Confidence and risk intervention: Escalation Agent.
- Escalation trigger: low confidence, unresolved issue, high-risk case, policy sensitivity, account-specific review, or missing approved documentation.

## Interfaces

- Frontend-to-API message submission.
- API-to-Application-Crew invocation.
- Application-Crew-to-API result.
- API-to-frontend response payload.
- Customer inquiry input.
- Agent-to-agent routing request.
- Knowledge base search interface.
- Escalation handoff interface for human review.

## Quality Attributes

## Security and Privacy

## Decisions

- Treat Support Agent, Knowledge Base Agent, and Escalation Agent as product-level agents, not AAMAD development personas.
- Treat the Step 2 task list as the initial conceptual workflow for the product.
- Use Crew with Sequential + Hierarchical orchestration for the initial product workflow.
- Use an API boundary between the frontend and the Application Crew.
- Use Angular with PrimeNG for the frontend.
- Keep backend API framework, Application Crew runtime, storage, and deployment decisions open until the Define phase clarifies constraints.

## Risks

- A long-running crew process may make the frontend feel unresponsive unless loading, timeout, or streaming behavior is defined.
- Without strict approved-source boundaries, knowledge retrieval could produce unsupported answers.
- Escalation handoffs may be incomplete if conversation context is not structured.
- Agent routing rules may need refinement once customer channels and issue categories are selected.
- Parallel knowledge lookup may introduce stale or conflicting context unless the Support Agent coordinates state explicitly.

## Verification Strategy

- Review `project-context/1.define/agents.md` against PRD requirements.
- Review `project-context/1.define/tasks.md` against PRD requirements and SAD data flow.
- Review `project-context/1.define/orchestration.md` against orchestration requirements.
- Review `project-context/1.define/frontend-integration.md` against frontend/API integration requirements.
- Confirm each routing path has a defined input, output, and owner before Build begins.

## Sources

- User-provided Step 1 agent list.
- User-provided Step 2 task list.
- User-provided Step 3 orchestration pattern.
- User-provided Step 4 frontend integration flow.
- User-provided frontend stack decision: PrimeNG.

## Assumptions

- The initial system can be described as a conceptual multi-agent workflow before a specific runtime is selected.
- "Crew" describes the product orchestration pattern and does not require selecting a runtime library yet.
- The frontend invokes the Application Crew through a backend API rather than directly.
- PrimeNG implies Angular as the frontend framework for this project.
- Human review remains required for escalated cases.

## Open Questions

- Which runtime architecture should host these agents?
- What data model should represent conversation context and escalation packets?
- What source system should provide documentation and FAQs?
- What confidence threshold should invoke the Escalation Agent?
- Should frontend responses stream or return after complete crew processing?
