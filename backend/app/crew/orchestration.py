from __future__ import annotations

import json
from typing import Any

from crewai import Crew, Process

from app.config import Settings
from app.crew.agents import build_escalation_agent, build_knowledge_base_agent, build_support_agent
from app.crew.schemas import CrewInput, CrewResult
from app.crew.tasks import build_tasks
from app.crew.tools import MarkdownKnowledgeBaseSearchTool


class CustomerSupportCrew:
    """Application Crew facade used by the FastAPI backend."""

    def __init__(self, settings: Settings) -> None:
        self.settings = settings
        self.search_tool = MarkdownKnowledgeBaseSearchTool(
            knowledge_base_path=settings.knowledge_base_path,
        )

    @classmethod
    def from_settings(cls, settings: Settings) -> "CustomerSupportCrew":
        return cls(settings=settings)

    def build(self) -> Crew:
        support_agent = build_support_agent(self.settings)
        knowledge_base_agent = build_knowledge_base_agent(self.settings, self.search_tool)
        escalation_agent = build_escalation_agent(self.settings)
        tasks = build_tasks(
            support_agent=support_agent,
            knowledge_base_agent=knowledge_base_agent,
            escalation_agent=escalation_agent,
            search_tool=self.search_tool,
        )

        return Crew(
            name="CustomerSupport Application Crew",
            agents=[knowledge_base_agent, escalation_agent],
            tasks=tasks,
            process=Process.hierarchical,
            manager_agent=support_agent,
            verbose=self.settings.crew_verbose,
            memory=False,
            share_crew=False,
        )

    def process_message(self, crew_input: CrewInput) -> CrewResult:
        crew = self.build()
        try:
            output = crew.kickoff(inputs=crew_input.to_crewai_inputs())
        except Exception as exc:
            return CrewResult.error(
                conversation_id=crew_input.conversation_id,
                message=f"The support workflow could not complete safely: {exc.__class__.__name__}",
            )

        return self._coerce_output(crew_input, output)

    def _coerce_output(self, crew_input: CrewInput, output: Any) -> CrewResult:
        raw = getattr(output, "raw", None) or str(output)
        json_dict = self._try_parse_json(raw)
        if json_dict:
            try:
                json_dict.setdefault("conversation_id", crew_input.conversation_id)
                return CrewResult.model_validate(json_dict)
            except Exception:
                pass

        return CrewResult(
            conversation_id=crew_input.conversation_id,
            response=raw,
            status="answered",
            confidence="unknown",
            agent_outputs=[{"agent": "Application Crew", "output": raw}],
        )

    @staticmethod
    def _try_parse_json(raw: str) -> dict[str, Any] | None:
        try:
            parsed = json.loads(raw)
        except json.JSONDecodeError:
            return None
        return parsed if isinstance(parsed, dict) else None
