# CustomerSupport Frontend Integration

## Purpose

Define the initial frontend-to-Application-Crew integration for the CustomerSupport example.

## Frontend Stack Decision

- Use Angular for the frontend application.
- Use PrimeNG as the primary UI component library.
- Use the Angular development server on port `4200` during local development.

## Integration Flow

1. The frontend captures a customer message.
2. The frontend sends the customer message to the backend API.
3. The backend API invokes the Application Crew.
4. The Application Crew processes the message using the selected Crew with Sequential + Hierarchical orchestration pattern.
5. The backend API returns the crew result to the frontend.
6. The frontend displays the response to the user.

## Frontend Responsibilities

- Capture the customer message.
- Submit the message through the API.
- Show loading, success, and error states.
- Display the returned response.
- Preserve enough local UI state to show the conversation flow.
- Use PrimeNG components for the customer support conversation interface.

## API Responsibilities

- Receive the customer message from the frontend.
- Validate the request shape.
- Attach or create conversation context.
- Invoke the Application Crew.
- Persist the customer message, crew result, knowledge references, and escalation packet when applicable.
- Return a display-ready response and metadata to the frontend.
- Return clear errors when processing fails.

## Application Crew Responsibilities

- Use the Support Agent as coordinator.
- Analyze the message.
- Invoke the Knowledge Base Agent when documentation lookup is needed.
- Formulate a response through the Support Agent.
- Invoke the Escalation Agent when confidence is low or human review is required.
- Return a response object that the frontend can display.

## Initial API Contract

Endpoint: `POST /api/messages`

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

## Display Rules

- Show `response` as the primary customer-facing message.
- Show escalation state when `status` is `escalated`.
- Show a clarification prompt when `status` is `clarification_needed`.
- Show source references when the response uses knowledge base content.
- Show an error state when `status` is `error`.

## Sources

- User-provided Step 4 frontend integration flow.
- User-provided frontend stack decision: PrimeNG.
- User-approved backend decisions: FastAPI, CrewAI, PostgreSQL, SQLAlchemy, Alembic, `POST /api/messages`, local Markdown knowledge base, synchronous request-response.
- `project-context/1.define/orchestration.md`.
- `project-context/1.define/tasks.md`.
- `project-context/1.define/backend-architecture.md`.

## Assumptions

- The frontend talks to a backend API rather than invoking the Application Crew directly.
- FastAPI owns Application Crew execution through CrewAI.
- PrimeNG implies an Angular frontend for this project.
- The MVP API returns responses synchronously after crew processing completes.

## Open Questions

- Should source references be visible to customers, support agents, or both?

## Verification

- The frontend sends user messages via API.
- The Application Crew processes each message.
- The response is returned to the frontend for display.

## Handoff Notes

- Use this artifact as input for frontend, backend, integration, and API feature specifications.
