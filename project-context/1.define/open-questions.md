# Open Questions

- Who are the primary users: support agents, managers, customers, admins, or a combination?
- Which backend API framework should be used for the example application?
- Which Application Crew runtime should be used for the example application?
- Should this exercise include subagents/parallel agent work, or stay single-agent until a later step?
- What is the intended deployment surface: local demo only, container, cloud app, or no deployment yet?
- Which customer channel should be modeled first: web chat, email, ticket form, or API?
- What documentation source should the Knowledge Base Agent search?
- Which criteria should automatically trigger escalation?
- What priority model should Task 1 use?
- What confidence threshold should Task 3 require before responding without escalation?
- What fields must be included in the escalation packet?
- What numeric or categorical confidence model should determine escalation?
- Should the Knowledge Base Agent always run for documentation-heavy categories, or only when the Support Agent requests it?
- What event or state model should represent sequential and parallel orchestration steps?
- Should responses stream to the frontend or return after full crew processing completes?
- Should source references be visible to customers, support agents, or both?
