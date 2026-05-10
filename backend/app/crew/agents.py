from crewai import Agent, LLM

from app.config import Settings
from app.crew.tools import MarkdownKnowledgeBaseSearchTool


def _llm(settings: Settings) -> LLM | None:
    if not settings.crew_model:
        return None
    return LLM(
        model=settings.crew_model,
        temperature=settings.crew_temperature,
    )


def build_support_agent(settings: Settings) -> Agent:
    return Agent(
        role="Support Agent",
        goal=(
            "Coordinate the customer inquiry workflow, classify the issue, choose the next "
            "action, and produce a safe customer-facing response or escalation decision."
        ),
        backstory=(
            "You are the first-line support coordinator for CustomerSupport. You keep the "
            "conversation focused, ask for clarification when needed, and never invent policy "
            "or troubleshooting claims that are not supported by approved sources."
        ),
        allow_delegation=True,
        llm=_llm(settings),
        verbose=settings.crew_verbose,
        max_iter=settings.crew_max_iter,
        max_execution_time=settings.crew_max_execution_time,
    )


def build_knowledge_base_agent(settings: Settings, search_tool: MarkdownKnowledgeBaseSearchTool) -> Agent:
    return Agent(
        role="Knowledge Base Agent",
        goal=(
            "Search approved local Markdown support documentation and return grounded answer "
            "notes, source references, and retrieval confidence."
        ),
        backstory=(
            "You are a retrieval specialist. You only use approved local Markdown sources, "
            "report gaps honestly, and do not write the final customer response."
        ),
        tools=[search_tool],
        allow_delegation=False,
        llm=_llm(settings),
        verbose=settings.crew_verbose,
        max_iter=settings.crew_max_iter,
        max_execution_time=settings.crew_max_execution_time,
    )


def build_escalation_agent(settings: Settings) -> Agent:
    return Agent(
        role="Escalation Agent",
        goal=(
            "Prepare concise, auditable human-review escalation packets for unresolved, "
            "low-confidence, high-risk, policy-sensitive, or account-specific cases."
        ),
        backstory=(
            "You are a human-review handoff specialist. You preserve context, make the "
            "escalation reason explicit, recommend priority, and never claim final resolution."
        ),
        allow_delegation=False,
        llm=_llm(settings),
        verbose=settings.crew_verbose,
        max_iter=settings.crew_max_iter,
        max_execution_time=settings.crew_max_execution_time,
    )
