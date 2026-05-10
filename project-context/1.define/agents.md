# CustomerSupport Agent Definitions

## Purpose

Define the initial product-level agents for the CustomerSupport example. These agents describe the customer support workflow inside the application; they are separate from AAMAD development personas.

## Agents

### Support Agent

**Responsibility:** Handles initial customer inquiries.

**Primary duties:**
- Receive and classify incoming customer messages.
- Ask clarifying questions when the issue is ambiguous.
- Provide basic responses when the answer is known and low risk.
- Route documentation-heavy questions to the Knowledge Base Agent.
- Route complex, sensitive, or unresolved issues to the Escalation Agent.

**Inputs:**
- Customer message.
- Customer context when available.
- Conversation history.
- Issue category and priority signals.

**Outputs:**
- Initial response.
- Clarifying question.
- Routing decision.
- Conversation summary for downstream agents.

### Knowledge Base Agent

**Responsibility:** Searches documentation and FAQs.

**Primary duties:**
- Search approved documentation, FAQs, troubleshooting guides, and policy content.
- Retrieve relevant snippets or article references.
- Summarize candidate answers for the Support Agent.
- Flag low-confidence or missing documentation cases.

**Inputs:**
- Search query from the Support Agent.
- Customer issue summary.
- Documentation corpus.
- FAQ and troubleshooting metadata.

**Outputs:**
- Relevant documentation references.
- Draft answer grounded in retrieved content.
- Confidence indicator.
- Documentation gap note when no useful answer is found.

### Escalation Agent

**Responsibility:** Handles complex issues requiring human review.

**Primary duties:**
- Identify cases that require human support, policy judgment, account review, or technical investigation.
- Prepare a concise escalation packet for a human reviewer.
- Preserve customer context, prior agent actions, and unresolved questions.
- Recommend urgency and target team when enough context exists.

**Inputs:**
- Conversation summary.
- Support Agent routing reason.
- Knowledge Base Agent findings when available.
- Customer context and priority signals.

**Outputs:**
- Escalation packet.
- Recommended priority.
- Suggested owner or team.
- Human review checklist.

## Routing Rules

- The Support Agent is the default entry point for customer inquiries.
- The Knowledge Base Agent is invoked when the issue is likely answerable from approved documentation or FAQs.
- The Escalation Agent is invoked when the issue is high risk, unresolved, account-specific, policy-sensitive, or outside the approved knowledge base.
- Human review is required before final resolution for escalated issues.

## Orchestration Roles

- Support Agent acts as the coordinator in the Crew with Sequential + Hierarchical pattern.
- Knowledge Base Agent works as a conditional parallel specialist when documentation lookup is needed.
- Escalation Agent intervenes when confidence is low, risk is high, or human review is required.
- Detailed orchestration rules live in `project-context/1.define/orchestration.md`.

## Related Tasks

- Task 1: Analyze Customer Inquiry is owned by the Support Agent.
- Task 2: Search Knowledge Base is owned by the Knowledge Base Agent.
- Task 3: Formulate Response is owned by the Support Agent.
- Task 4: Escalate If Needed is owned by the Escalation Agent.
- Detailed task definitions live in `project-context/1.define/tasks.md`.

## Sources

- User-provided Step 1 agent list.
- User-provided Step 2 task list.
- User-provided Step 3 orchestration pattern.

## Assumptions

- The initial CustomerSupport product will demonstrate a multi-agent customer inquiry workflow.
- The knowledge base contains approved documentation and FAQs, even if the storage technology is not selected yet.
- Escalations are prepared by the system but resolved or approved by a human reviewer.

## Open Questions

- What customer channels should the Support Agent accept first: web chat, email, ticket form, or API?
- What documentation source should the Knowledge Base Agent search?
- Which criteria should automatically trigger escalation?

## Verification

- Agent responsibilities, inputs, and outputs are defined for the three requested agents.
- Routing rules cover the default path and escalation path.
- Step 2 tasks are mapped to the correct product agents.
- Step 3 orchestration roles are mapped to the correct product agents.

## Handoff Notes

- Use this artifact as input for PRD requirements, SAD components, and future feature specifications.
