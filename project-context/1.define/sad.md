# Solution Architecture Document: CustomerSupport

## Context

CustomerSupport is an MVP customer inquiry workflow that uses a product-level Application Crew to analyze incoming messages, search approved knowledge, produce a customer-facing response, and prepare human-review escalations when the system should not resolve the issue automatically.

The approved product agents are Support Agent, Knowledge Base Agent, and Escalation Agent. These agents are part of the application runtime and are separate from AAMAD development personas. The current phase is Define; this document establishes architecture, interfaces, orchestration patterns, quality attributes, risks, and verification strategy before broad Build work begins.

## Architecture Overview

CustomerSupport uses an Angular PrimeNG frontend, a FastAPI backend, a CrewAI Application Crew, PostgreSQL persistence, SQLAlchemy data access, Alembic migrations, and a local Markdown knowledge base for MVP retrieval.

The Application Crew follows a Sequential + Hierarchical orchestration pattern:

- Sequential: customer inquiry processing advances through intake analysis, optional knowledge lookup, response formulation, and conditional escalation.
- Hierarchical: the Support Agent coordinates the workflow, owns routing decisions, and integrates specialist outputs.
- Conditional parallel: the Knowledge Base Agent can search approved Markdown sources while the Support Agent preserves conversation context and prepares response structure.
- Confidence and risk intervention: the Escalation Agent prepares a human-review packet when confidence is low, documentation is missing, the issue remains unresolved, or risk criteria apply.

The MVP API behavior is synchronous request-response through `POST /api/messages`. Streaming, external ticketing integrations, external knowledge systems, and automated final resolution of escalated cases are deferred.

## Components

- Angular PrimeNG Frontend: captures customer messages, submits them to the backend API, displays responses, clarification prompts, escalation state, loading state, and error state.
- FastAPI Backend API: validates requests, loads or creates conversation context, invokes the Application Crew, persists workflow records, and returns a display-ready response.
- CrewAI Application Crew: runtime boundary for Support Agent, Knowledge Base Agent, Escalation Agent, tasks, tools, and crew-level execution controls.
- Support Agent: coordinator and default entry point. Owns inquiry analysis, classification, routing, response formulation, and final crew result selection.
- Knowledge Base Agent: conditional retrieval specialist. Searches the approved local Markdown corpus and returns references, grounded answer notes, and confidence.
- Escalation Agent: risk and human-review specialist. Builds escalation packets and priority recommendations for cases that should leave automated handling.
- Local Markdown Knowledge Base: approved MVP source corpus for support policies, FAQs, troubleshooting, and product documentation.
- Conversation Context: shared state containing conversation history, current message, customer context, issue summary, routing decisions, task outputs, knowledge references, confidence, and unresolved questions.
- PostgreSQL Database: stores conversations, messages, agent task outputs, crew responses, knowledge references used, escalation packets, status, and priority.
- SQLAlchemy Data Access: maps backend domain models to PostgreSQL tables and provides repository/session boundaries.
- Alembic Migrations: versions schema changes and protects database drift during Build.
- Human Reviewer: support-side actor who reviews escalation packets and owns final resolution for escalated cases.

## Application Crew Architecture

### Crew Boundary

The Application Crew is invoked by the FastAPI backend, not directly by the frontend. The backend owns authentication assumptions, request validation, persistence, timeout handling, and API response shaping. The CrewAI runtime owns task execution, agent collaboration, and structured task outputs.

The crew receives a normalized `CrewInput` from the backend:

- `conversation_id`
- `message_id`
- `customer_message`
- `conversation_history`
- `customer_context`
- `available_sources`
- `runtime_limits`

The crew returns a structured `CrewResult`:

- `status`: `answered`, `clarification_needed`, `escalated`, or `error`
- `response`: customer-facing response or clarification prompt
- `confidence`: `high`, `medium`, `low`, or `unknown`
- `issue_category`
- `priority`
- `sources`
- `agent_outputs`
- `routing_trace`
- `escalation_packet` when applicable

### Agent Definitions

#### Support Agent

Role: coordinator, inquiry analyst, response owner.

Primary tasks:

- Analyze the customer inquiry.
- Classify issue category and priority.
- Decide whether knowledge lookup is needed.
- Ask for clarification when required information is missing.
- Formulate the customer-facing response.
- Route to escalation when confidence, risk, or policy conditions require human review.

Inputs:

- Customer message.
- Conversation history.
- Customer context.
- Knowledge Base Agent findings when available.
- Escalation criteria and confidence policy.

Outputs:

- Inquiry summary.
- Issue category and priority estimate.
- Routing decision and reason.
- Customer-facing response or clarification question.
- Escalation recommendation when required.

Guardrails:

- Does not invent unsupported policy or troubleshooting claims.
- Does not mark escalated cases finally resolved.
- Must include source references when using knowledge base content.

#### Knowledge Base Agent

Role: approved-source retrieval and grounded answer specialist.

Primary tasks:

- Search local Markdown documentation and FAQs when invoked.
- Return relevant source references and answer notes.
- Identify documentation gaps or conflicting source content.
- Provide a confidence indicator for retrieval quality.

Inputs:

- Search query, issue category, and inquiry summary from the Support Agent.
- Approved Markdown knowledge corpus.
- Search limits and source inclusion rules.

Outputs:

- Source references with title and reference path or identifier.
- Grounded answer notes.
- Confidence indicator.
- Documentation gap note when no useful source is found.

Guardrails:

- Uses only approved local Markdown sources for MVP.
- Returns source references without directly owning the customer-facing response.
- Flags missing or ambiguous documentation instead of filling gaps from general knowledge.

#### Escalation Agent

Role: human-review packet and risk intervention specialist.

Primary tasks:

- Evaluate unresolved, low-confidence, high-risk, policy-sensitive, or account-specific cases.
- Prepare an escalation packet for a human reviewer.
- Recommend priority and suggested owner/team when enough information is available.
- Preserve unresolved questions and prior agent actions.

Inputs:

- Inquiry summary.
- Support Agent routing reason.
- Knowledge Base Agent findings when available.
- Customer context and priority signals.
- Draft response or unresolved question when available.

Outputs:

- Escalation packet.
- Escalation reason.
- Recommended priority.
- Suggested owner/team.
- Human review checklist.

Guardrails:

- Does not provide final resolution for escalated cases.
- Keeps the human reviewer handoff concise, auditable, and complete enough to continue work.

## Task Architecture

| Task | Owner | Trigger | Output | Completion Criteria |
| --- | --- | --- | --- | --- |
| Analyze Customer Inquiry | Support Agent | Every `POST /api/messages` crew invocation | Inquiry summary, issue category, priority estimate, next action | Request is summarized, ambiguity is identified, next task is selected |
| Search Knowledge Base | Knowledge Base Agent | Support Agent determines approved-source lookup is needed | Sources, grounded notes, confidence, documentation gap note | Returned information is tied to approved sources and can support response or escalation |
| Formulate Response | Support Agent | Inquiry analysis complete; knowledge results included when available | Customer-facing answer, clarification prompt, or escalation decision | Response addresses the inquiry, is grounded when sources are used, and avoids unsafe final claims |
| Escalate If Needed | Escalation Agent | Low confidence, unresolved issue, high risk, policy sensitivity, account-specific review, missing approved documentation | Escalation packet, priority, suggested owner/team, review checklist | Escalation reason is explicit and final resolution remains with a human reviewer |

## Orchestration Patterns

### Primary Flow: Direct Answer

1. Frontend submits a customer message to `POST /api/messages`.
2. FastAPI validates the request, creates or loads conversation context, persists the customer message, and invokes the Application Crew.
3. Support Agent analyzes the inquiry.
4. Support Agent determines the issue is low risk and answerable without additional retrieval.
5. Support Agent formulates the customer-facing response.
6. FastAPI persists task outputs and crew result.
7. Frontend displays the response.

### Retrieval Flow: Grounded Answer

1. Support Agent analyzes the inquiry and determines approved-source grounding is needed.
2. Support Agent invokes Knowledge Base Agent with search terms, issue category, and inquiry summary.
3. Knowledge Base Agent searches the local Markdown corpus and returns source references, grounded notes, and confidence.
4. Support Agent formulates a customer-facing response using only approved-source findings.
5. If confidence is sufficient, FastAPI persists the response and references, then returns `answered`.
6. If confidence is insufficient, Support Agent routes to escalation or asks a clarifying question.

### Clarification Flow

1. Support Agent identifies missing information that blocks a safe answer or routing decision.
2. Support Agent returns a concise customer-facing clarification question.
3. FastAPI persists status `clarification_needed`.
4. Frontend displays the prompt and keeps the conversation active.

### Escalation Flow

1. Support Agent detects escalation criteria or receives low-confidence/missing-source findings.
2. Support Agent invokes Escalation Agent with conversation summary, routing reason, and available findings.
3. Escalation Agent prepares an escalation packet, priority, suggested owner/team, and review checklist.
4. FastAPI persists escalation data and returns status `escalated`.
5. Human reviewer owns final resolution.

### Error and Timeout Flow

1. FastAPI enforces runtime limits around crew execution.
2. If crew execution fails or times out, FastAPI persists available diagnostic state without exposing secrets.
3. API returns status `error` with a safe frontend message.
4. Operational logs retain enough context for debugging.

## Data Flow

1. Customer submits an inquiry in the Angular PrimeNG frontend.
2. Frontend sends `POST /api/messages` with message, optional conversation ID, and optional customer context.
3. FastAPI validates the payload and persists the customer message.
4. FastAPI creates `CrewInput` from persisted context and approved runtime configuration.
5. CrewAI executes the Application Crew.
6. Support Agent performs inquiry analysis and selects the next action.
7. Knowledge Base Agent searches approved Markdown content when invoked.
8. Support Agent formulates an answer, clarification prompt, or escalation decision.
9. Escalation Agent prepares a human-review packet when invoked.
10. CrewAI returns `CrewResult` to FastAPI.
11. FastAPI persists crew response, agent task outputs, source references, routing trace, and escalation packet when applicable.
12. FastAPI returns a display-ready response to the frontend.
13. Frontend displays answer, clarification, escalation, loading, or error state.

## Interfaces

### Frontend to Backend

Endpoint: `POST /api/messages`

Request:

```json
{
  "message": "string",
  "conversationId": "string | null",
  "customerContext": {
    "customerId": "string | null",
    "metadata": {}
  }
}
```

Response:

```json
{
  "conversationId": "string",
  "response": "string",
  "status": "answered | clarification_needed | escalated | error",
  "confidence": "high | medium | low | unknown",
  "sources": [
    {
      "title": "string",
      "reference": "string"
    }
  ],
  "escalation": {
    "required": true,
    "reason": "string",
    "priority": "low | medium | high | urgent"
  }
}
```

### Backend to Crew

Interface: in-process service boundary for MVP.

Responsibilities:

- Build normalized `CrewInput`.
- Apply runtime limits.
- Invoke CrewAI crew.
- Validate structured `CrewResult`.
- Convert crew failures into safe API errors.

### Crew to Knowledge Base

Interface: local Markdown reader/search tool.

Responsibilities:

- Restrict retrieval to approved files.
- Return title, reference path or identifier, and content snippet or summary.
- Report empty results and ambiguous matches.

### Backend to Database

Interface: SQLAlchemy repositories with Alembic-managed schema.

Responsibilities:

- Persist conversation and message records.
- Persist agent task outputs and routing traces.
- Persist source references used in responses.
- Persist escalation packet, priority, owner/team suggestion, and status.

### Escalation Handoff

Interface: persisted escalation packet for human review.

Minimum fields:

- Conversation ID.
- Customer message and conversation summary.
- Escalation reason.
- Priority.
- Suggested owner/team when available.
- Knowledge references and confidence when available.
- Prior agent actions.
- Unresolved questions.
- Human review checklist.

## Persistence Model

Initial logical entities:

- Conversation: ID, status, customer context reference, timestamps.
- Message: conversation ID, sender type, content, timestamps.
- AgentTaskOutput: conversation ID, task name, agent name, structured output, confidence, timestamps.
- CrewResponse: conversation ID, status, response text, confidence, issue category, priority, timestamps.
- KnowledgeReference: conversation ID, task output ID, title, reference, source type, relevance/confidence.
- EscalationPacket: conversation ID, reason, summary, priority, suggested owner/team, checklist, status, timestamps.
- RoutingTrace: conversation ID, from agent, to agent/task, decision, reason, timestamps.

The exact table design remains a Build-phase task, but each schema change must be captured through Alembic once implementation begins.

## Quality Attributes

- Groundedness: knowledge-backed responses must cite approved Markdown sources.
- Auditability: routing decisions, task outputs, knowledge references, and escalation reasons must be persisted.
- Responsiveness: synchronous crew execution must use loading states, timeout handling, and safe errors.
- Maintainability: agent prompts/configuration, tool definitions, and runtime limits should be explicit and easy to adjust.
- Extensibility: local Markdown retrieval should be replaceable by a future external search or vector retrieval layer behind the same knowledge interface.
- Reliability: crew result validation should prevent malformed runtime output from reaching the frontend unchecked.
- Human oversight: escalated cases require human review before final resolution.

## Security and Privacy

- Do not expose API keys, model credentials, or secret runtime settings in source-controlled artifacts, logs, or user-visible errors.
- Treat customer context and conversation history as sensitive application data.
- Limit Knowledge Base Agent tools to approved local Markdown sources for MVP.
- Persist only the customer context needed for continuity, review, and auditability.
- Return safe frontend error messages while storing diagnostic details in server-side logs.
- Defer authentication and authorization design until the first user/channel surface is selected.

## Decisions

- Use Angular with PrimeNG for the frontend.
- Use FastAPI for the backend API.
- Use CrewAI for the Application Crew runtime.
- Use PostgreSQL for persistence.
- Use SQLAlchemy for data access.
- Use Alembic for database schema versioning.
- Use local Markdown files as the MVP knowledge base source.
- Use `POST /api/messages` as the initial message endpoint.
- Use synchronous request-response for MVP API behavior.
- Treat Support Agent, Knowledge Base Agent, and Escalation Agent as product-level agents, not AAMAD development personas.
- Use Support Agent as the default entry point and crew coordinator.
- Use Sequential + Hierarchical orchestration with conditional knowledge lookup and conditional escalation.
- Require human review for escalated cases before final resolution.
- Keep streaming, external ticketing, external knowledge retrieval, and deployment decisions out of MVP architecture until approved.

## Risks

- Synchronous crew execution may feel slow without frontend loading, timeout, and retry/error states.
- Knowledge retrieval may produce unsupported answers if approved-source boundaries are not enforced.
- The Support Agent and Knowledge Base Agent may duplicate reasoning unless task ownership remains explicit.
- Escalation quality may be poor if conversation summaries, routing reasons, and unresolved questions are not structured.
- Confidence thresholds are not yet defined, which can make routing inconsistent.
- Local Markdown search may be insufficient for production-scale retrieval.
- CrewAI output may be malformed unless structured result validation is implemented.
- Database migrations can drift from models unless Alembic is used consistently.

## Verification Strategy

- Review `project-context/1.define/agents.md` to confirm each agent has responsibility, inputs, outputs, routing rules, and guardrails.
- Review `project-context/1.define/tasks.md` to confirm each task has owner, trigger, output, and completion criteria.
- Review `project-context/1.define/orchestration.md` to confirm direct answer, retrieval, clarification, escalation, and error paths are represented.
- Review `project-context/1.define/backend-architecture.md` to confirm the FastAPI, CrewAI, PostgreSQL, SQLAlchemy, Alembic, Markdown KB, and synchronous API decisions remain aligned.
- During Build, add tests or smoke checks for request validation, crew result validation, persistence writes, knowledge-source restriction, and escalation output shape.
- Before Build begins, resolve or explicitly defer confidence thresholds, escalation packet schema, first customer channel, and authentication assumptions.

## Sources

- User request to design the Application Crew Architecture using the System Architect persona.
- `project-context/1.define/prd.md`.
- `project-context/1.define/agents.md`.
- `project-context/1.define/tasks.md`.
- `project-context/1.define/orchestration.md`.
- `project-context/1.define/backend-architecture.md`.
- `.codex/aamad/personas/system-arch.md`.
- `.codex/aamad/adapters/crewai.md`.

## Assumptions

- CrewAI will host the initial product crew workflow.
- The frontend invokes the Application Crew through the backend API rather than directly.
- PrimeNG implies Angular as the frontend framework for this project.
- Human review remains required for escalated cases.
- Local Markdown files are approved and curated before they are exposed to Knowledge Base Agent retrieval.
- Runtime model/provider selection is deferred until Build configuration.

## Open Questions

- Which customer channel should be modeled first: web chat, email, ticket form, or API?
- What confidence threshold should trigger escalation?
- What priority model should Task 1 use?
- Should confidence be numeric, categorical, or both?
- What exact database tables and relationships should be created first?
- What Markdown structure should the local knowledge base use?
- Should source references be visible to customers, support agents, or both?
- What authentication and authorization model is required for customer and support-side access?

## Handoff Notes

- Use this SAD as the architecture source for Build planning once reviewed.
- Keep `project-context/1.define/agents.md`, `tasks.md`, `orchestration.md`, and `backend-architecture.md` aligned when agent behavior, task contracts, or runtime decisions change.
- Do not begin broad Build work until Define-phase open questions are resolved or explicitly deferred.
