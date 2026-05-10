import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from crewai import Process

from app.config import DEFAULT_CREW_MODEL, Settings
from app.crew.orchestration import CustomerSupportCrew
from app.crew.schemas import CrewInput
from app.crew.tools import MarkdownKnowledgeBaseSearchTool


class ApplicationCrewTests(unittest.TestCase):
    def test_settings_default_to_gemini_preview_model(self) -> None:
        settings = Settings(knowledge_base_path=Path("backend/app/knowledge_base"))

        self.assertEqual(settings.crew_model, DEFAULT_CREW_MODEL)

    def test_builds_hierarchical_crew_with_expected_agents_and_tasks(self) -> None:
        settings = Settings(crew_model=None, knowledge_base_path=Path("backend/app/knowledge_base"))
        crew = CustomerSupportCrew.from_settings(settings).build()

        self.assertEqual(crew.process, Process.hierarchical)
        self.assertEqual(crew.manager_agent.role, "Support Agent")
        self.assertEqual(len(crew.agents), 2)
        self.assertEqual(len(crew.tasks), 4)
        self.assertEqual([agent.role for agent in crew.agents], [
            "Knowledge Base Agent",
            "Escalation Agent",
        ])
        self.assertEqual([task.name for task in crew.tasks], [
            "Analyze Customer Inquiry",
            "Search Knowledge Base",
            "Formulate Response",
            "Escalate If Needed",
        ])

    def test_crew_input_maps_to_crewai_inputs(self) -> None:
        crew_input = CrewInput(
            conversation_id="conversation-1",
            message_id="message-1",
            customer_message="My payment failed.",
        )

        self.assertEqual(
            crew_input.to_crewai_inputs()["customer_message"],
            "My payment failed.",
        )

    def test_markdown_search_tool_returns_approved_source_reference(self) -> None:
        with TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "billing.md").write_text(
                "# Billing\n\nPayment failure questions may need billing review.",
                encoding="utf-8",
            )
            tool = MarkdownKnowledgeBaseSearchTool(knowledge_base_path=root)

            result = tool._run(query="payment failed billing")

        self.assertIn("Title: Billing", result)
        self.assertIn("Reference: billing.md", result)
        self.assertIn("Payment failure", result)


if __name__ == "__main__":
    unittest.main()
