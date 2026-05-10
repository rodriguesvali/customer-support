# CustomerSupport Orchestration Pattern

## Purpose

Define the initial orchestration pattern for the CustomerSupport product agents and tasks.

## Selected Pattern

Use a Crew with a Sequential + Hierarchical orchestration pattern.

## Pattern Definition

- **Crew:** The Support Agent, Knowledge Base Agent, and Escalation Agent operate as one coordinated customer support crew.
- **Sequential flow:** The customer inquiry moves through the task sequence from analysis to knowledge lookup, response formulation, and conditional escalation.
- **Hierarchical coordination:** The Support Agent acts as the coordinator for the customer inquiry workflow and decides when to invoke other agents.
- **Conditional parallel support:** The Knowledge Base Agent works in parallel with Support Agent reasoning when approved documentation or FAQ lookup is needed.
- **Confidence-based intervention:** The Escalation Agent intervenes when confidence is low, the issue is unresolved, the case is high risk, or human review is required.

## Agent Roles in Orchestration

### Support Agent

**Role:** Coordinator

**Responsibilities:**
- Own the customer inquiry workflow from intake through response or escalation.
- Start Task 1: Analyze Customer Inquiry.
- Invoke the Knowledge Base Agent when documentation lookup is needed.
- Formulate the final customer-facing response when confidence is sufficient.
- Invoke the Escalation Agent when confidence is low or the issue requires human review.

### Knowledge Base Agent

**Role:** Conditional parallel specialist

**Responsibilities:**
- Execute Task 2: Search Knowledge Base when requested by the Support Agent.
- Work from the inquiry summary, issue category, and search terms provided by the Support Agent.
- Return grounded answer notes, references, and confidence signals without directly owning the customer response.

### Escalation Agent

**Role:** Confidence and risk intervention specialist

**Responsibilities:**
- Execute Task 4: Escalate If Needed when invoked by the Support Agent.
- Intervene when knowledge confidence is low, the issue remains unresolved, or the case is sensitive, high risk, account-specific, or policy-dependent.
- Prepare a human-review escalation packet instead of directly resolving the case.

## Orchestration Flow

1. Frontend sends the customer message to the backend API.
2. Backend API invokes the Application Crew.
3. Support Agent receives the customer inquiry and coordinates the workflow.
4. Support Agent performs Task 1: Analyze Customer Inquiry.
5. If documentation is needed, Knowledge Base Agent performs Task 2 while the Support Agent preserves conversation context and routing state.
6. Support Agent performs Task 3: Formulate Response using inquiry analysis and Knowledge Base Agent results when available.
7. If confidence is low or escalation criteria are met, Escalation Agent performs Task 4: Escalate If Needed.
8. Backend API returns the crew result to the frontend for display.
9. Human review is required before final resolution of escalated cases.

## Decision Rules

- Use direct response only when the Support Agent has enough context and confidence.
- Invoke the Knowledge Base Agent when the answer should be grounded in approved documentation or FAQs.
- Invoke the Escalation Agent when confidence is low, documentation is missing, the issue is unresolved, or risk signals are present.
- Preserve conversation context across every orchestration step.
- The Support Agent remains accountable for routing decisions even when specialist agents contribute.

## Sources

- User-provided Step 3 orchestration pattern.
- User-provided Step 4 frontend integration flow.
- `project-context/1.define/agents.md`.
- `project-context/1.define/tasks.md`.
- `project-context/1.define/frontend-integration.md`.

## Assumptions

- "Crew" describes the product agent collaboration pattern and does not require selecting a specific runtime library yet.
- Knowledge Base Agent work may run alongside Support Agent reasoning but returns results to the Support Agent for response formulation.
- Confidence thresholds are not defined yet and should be specified before implementation.

## Open Questions

- What numeric or categorical confidence model should determine escalation?
- Should the Knowledge Base Agent always run for documentation-heavy categories, or only when the Support Agent requests it?
- What event or state model should represent sequential and parallel orchestration steps?

## Verification

- The selected pattern is documented as Crew with Sequential + Hierarchical orchestration.
- Support Agent is documented as coordinator.
- Knowledge Base Agent is documented as conditional parallel support.
- Escalation Agent is documented as intervening on low confidence and risk.

## Handoff Notes

- Use this artifact as input for future architecture decisions, runtime selection, workflow diagrams, and implementation planning.
