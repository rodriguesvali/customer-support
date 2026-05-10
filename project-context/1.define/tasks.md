# CustomerSupport Task Definitions

## Purpose

Define the initial product task sequence for the CustomerSupport example. These tasks describe the customer inquiry workflow performed by the product-level agents.

## Tasks

### Task 1: Analyze Customer Inquiry

**Owner:** Support Agent

**Goal:** Understand the customer's request well enough to classify it, determine urgency, and select the next action.

**Inputs:**
- Customer message.
- Conversation history when available.
- Customer context when available.
- Known issue categories and priority signals.

**Expected output:**
- Inquiry summary.
- Issue category.
- Priority estimate.
- Clarifying question, knowledge base request, draft response path, or escalation recommendation.

**Completion criteria:**
- The customer's request is summarized.
- The next task is selected.
- Missing context is identified when the inquiry is ambiguous.

### Task 2: Search Knowledge Base

**Owner:** Knowledge Base Agent

**Goal:** Retrieve approved documentation or FAQ content that can support a grounded answer.

**Inputs:**
- Inquiry summary from the Support Agent.
- Search terms or issue category.
- Approved documentation and FAQ corpus.

**Expected output:**
- Relevant documentation references.
- Grounded answer notes.
- Confidence indicator.
- Documentation gap note when no useful source is found.

**Completion criteria:**
- Returned information is tied to approved sources.
- Confidence is recorded.
- The Support Agent has enough context to formulate a response or escalate.

### Task 3: Formulate Response

**Owner:** Support Agent

**Goal:** Prepare a customer-facing answer using the inquiry analysis and any retrieved knowledge base content.

**Inputs:**
- Inquiry summary.
- Knowledge Base Agent findings when available.
- Customer context.
- Conversation history.

**Expected output:**
- Customer-facing response draft.
- Follow-up question when needed.
- Escalation decision when the answer cannot be completed safely.

**Completion criteria:**
- The response addresses the customer's inquiry.
- The response is grounded in approved knowledge when documentation is used.
- The response avoids final claims when escalation or human review is required.

### Task 4: Escalate If Needed

**Owner:** Escalation Agent

**Goal:** Prepare complex, sensitive, high-risk, or unresolved cases for human review.

**Inputs:**
- Inquiry summary.
- Support Agent routing reason.
- Knowledge Base Agent findings when available.
- Customer context and priority signals.
- Draft response or unresolved question when available.

**Expected output:**
- Escalation packet.
- Recommended priority.
- Suggested owner or team.
- Human review checklist.

**Completion criteria:**
- The escalation packet gives the human reviewer enough context to continue.
- The reason for escalation is explicit.
- No escalated case is marked as finally resolved without human review.

## Task Flow

1. Frontend sends the customer message to the backend API.
2. Backend API invokes the Application Crew.
3. Support Agent analyzes the customer inquiry.
4. Knowledge Base Agent searches approved knowledge when documentation is needed.
5. Support Agent formulates a customer-facing response.
6. Escalation Agent prepares a human-review handoff when the inquiry cannot be safely resolved by the Support Agent.
7. Backend API returns the crew result to the frontend for display.

## Orchestration Pattern

- Use a Crew with Sequential + Hierarchical orchestration.
- The Support Agent coordinates the task flow.
- The Knowledge Base Agent works in parallel when documentation lookup is needed.
- The Escalation Agent intervenes when confidence is low, risk is high, or human review is required.
- Detailed orchestration rules live in `project-context/1.define/orchestration.md`.

## Sources

- User-provided Step 2 task list.
- User-provided Step 3 orchestration pattern.
- User-provided Step 4 frontend integration flow.
- `project-context/1.define/agents.md`.

## Assumptions

- The Support Agent remains the workflow owner before and after knowledge base lookup.
- Knowledge base search is optional and only invoked when the inquiry needs sourced information.
- Escalation is conditional and depends on risk, confidence, policy sensitivity, or unresolved context.
- Sequential task flow is coordinated hierarchically by the Support Agent.

## Open Questions

- What priority model should Task 1 use?
- What confidence threshold should Task 3 require before responding without escalation?
- What fields must be included in the escalation packet?

## Verification

- All four requested tasks are defined with owners, inputs, outputs, and completion criteria.
- Each task maps to one of the Step 1 product agents.
- The Step 3 orchestration pattern is referenced from the task flow.

## Handoff Notes

- Use this artifact as input for workflow diagrams, user stories, feature specifications, and implementation planning.
