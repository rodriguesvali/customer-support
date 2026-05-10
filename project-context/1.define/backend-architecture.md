# CustomerSupport Backend Architecture

## Purpose

Define the backend stack and MVP backend architecture for CustomerSupport.

## Stack Decisions

- Backend API framework: FastAPI.
- Application Crew runtime: CrewAI.
- Database: PostgreSQL.
- ORM and database access: SQLAlchemy.
- Database versioning and migrations: Alembic.
- Knowledge base source for MVP: local Markdown files.
- API interaction model for MVP: synchronous request-response.

## Initial API Endpoint

### `POST /api/messages`

Receives a customer message from the Angular PrimeNG frontend, invokes the Application Crew, persists the relevant conversation state, and returns a display-ready response.

### Request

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

### Response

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

## Persistence Scope

Persist the data needed to support conversation continuity, auditability, and human review.

Initial persistence targets:
- Conversations.
- Customer messages.
- Crew responses.
- Agent task outputs.
- Knowledge base search results used in responses.
- Escalation packets.
- Escalation status and priority.

## Database Versioning

- Use Alembic migrations for every database schema change.
- Keep migrations in source control.
- Do not mutate database schema outside migrations once the backend exists.
- Run migrations during local setup only when the backend Alembic configuration exists.

## Knowledge Base MVP

- Store approved documentation as local Markdown files under the backend package.
- The Knowledge Base Agent reads from this local Markdown corpus for the MVP.
- Each returned source should include a title and reference path or identifier.
- Vector search and external knowledge systems are deferred until needed.

## Request-Response Model

- The MVP returns a response after the Application Crew completes processing.
- Streaming responses are deferred.
- The frontend should show loading and timeout/error states while the request is in progress.

## Sources

- User-approved backend decisions.
- `project-context/1.define/frontend-integration.md`.
- `project-context/1.define/orchestration.md`.

## Assumptions

- FastAPI OpenAPI output will be useful for frontend integration.
- CrewAI can host the initial Support Agent, Knowledge Base Agent, and Escalation Agent workflow.
- PostgreSQL is sufficient for the MVP persistence scope.

## Open Questions

- What exact database tables and relationships should be created first?
- What Markdown structure should the local knowledge base use?
- What confidence threshold should trigger escalation?

## Verification

- Backend stack decisions are explicit.
- Persistence and database versioning approach are defined.
- Initial endpoint and request-response model are defined.

## Handoff Notes

- Use this artifact as the primary backend input for Build planning and implementation.
