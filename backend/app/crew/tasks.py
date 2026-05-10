from crewai import Agent, Task

from app.crew.schemas import (
    CrewResult,
    InquiryAnalysisOutput,
    KnowledgeSearchOutput,
    ResponseDraftOutput,
)
from app.crew.tools import MarkdownKnowledgeBaseSearchTool


def build_tasks(
    support_agent: Agent,
    knowledge_base_agent: Agent,
    escalation_agent: Agent,
    search_tool: MarkdownKnowledgeBaseSearchTool,
) -> list[Task]:
    analyze_task = Task(
        name="Analyze Customer Inquiry",
        description=(
            "Analyze customer message '{customer_message}' for conversation '{conversation_id}'. "
            "Use conversation_history and customer_context when present. Classify the issue, "
            "estimate priority, identify missing context, and choose one next action: "
            "direct_answer, knowledge_lookup, clarification, or escalation."
        ),
        expected_output=(
            "A valid JSON object with inquiry_summary, issue_category, priority, next_action, "
            "routing_reason, and missing_context."
        ),
        agent=support_agent,
        output_pydantic=InquiryAnalysisOutput,
    )

    knowledge_task = Task(
        name="Search Knowledge Base",
        description=(
            "If the analysis indicates knowledge_lookup or the answer should be grounded in "
            "approved documentation, search the local Markdown knowledge base for the issue. "
            "If lookup is not needed, return an empty sources list, confidence unknown, and a "
            "brief note explaining that retrieval was skipped."
        ),
        expected_output=(
            "A valid JSON object with sources, grounded_notes, confidence, and "
            "documentation_gap_note. Every source must include title and reference."
        ),
        agent=knowledge_base_agent,
        context=[analyze_task],
        tools=[search_tool],
        output_pydantic=KnowledgeSearchOutput,
    )

    response_task = Task(
        name="Formulate Response",
        description=(
            "Prepare the customer-facing response for conversation '{conversation_id}'. Use the "
            "inquiry analysis and knowledge base findings. Ask a clarification question when "
            "required information is missing. If confidence is low, documentation is missing, "
            "or the issue is risky/account-specific/policy-sensitive, set status to escalated "
            "and include an escalation_reason instead of claiming final resolution."
        ),
        expected_output=(
            "A valid JSON object with response, status, confidence, issue_category, priority, "
            "sources, and optional escalation_reason."
        ),
        agent=support_agent,
        context=[analyze_task, knowledge_task],
        output_pydantic=ResponseDraftOutput,
    )

    escalation_task = Task(
        name="Escalate If Needed",
        description=(
            "Create the final CrewResult JSON. If the response status is escalated, prepare an "
            "escalation_packet with reason, priority, summary, suggested_owner when known, "
            "checklist, and unresolved_questions. If escalation is not needed, set "
            "escalation_packet to null. Always include conversation_id '{conversation_id}', "
            "status, response, confidence, sources, agent_outputs, and routing_trace."
        ),
        expected_output=(
            "A valid JSON object matching CrewResult: conversation_id, response, status, "
            "confidence, issue_category, priority, sources, agent_outputs, routing_trace, "
            "and escalation_packet."
        ),
        agent=escalation_agent,
        context=[analyze_task, knowledge_task, response_task],
        output_pydantic=CrewResult,
    )

    return [analyze_task, knowledge_task, response_task, escalation_task]

