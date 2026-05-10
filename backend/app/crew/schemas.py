from typing import Any, Literal

from pydantic import BaseModel, Field


Confidence = Literal["high", "medium", "low", "unknown"]
CrewStatus = Literal["answered", "clarification_needed", "escalated", "error"]
Priority = Literal["low", "medium", "high", "urgent"]


class KnowledgeSource(BaseModel):
    title: str
    reference: str


class EscalationPacket(BaseModel):
    reason: str
    priority: Priority = "medium"
    summary: str
    suggested_owner: str | None = None
    checklist: list[str] = Field(default_factory=list)
    unresolved_questions: list[str] = Field(default_factory=list)


class CrewInput(BaseModel):
    conversation_id: str
    message_id: str
    customer_message: str
    conversation_history: list[dict[str, Any]] = Field(default_factory=list)
    customer_context: dict[str, Any] = Field(default_factory=dict)
    available_sources: list[str] = Field(default_factory=list)
    runtime_limits: dict[str, Any] = Field(default_factory=dict)

    def to_crewai_inputs(self) -> dict[str, Any]:
        return {
            "conversation_id": self.conversation_id,
            "message_id": self.message_id,
            "customer_message": self.customer_message,
            "conversation_history": self.conversation_history,
            "customer_context": self.customer_context,
            "available_sources": self.available_sources,
            "runtime_limits": self.runtime_limits,
        }


class InquiryAnalysisOutput(BaseModel):
    inquiry_summary: str
    issue_category: str
    priority: Priority = "medium"
    next_action: Literal["direct_answer", "knowledge_lookup", "clarification", "escalation"]
    routing_reason: str
    missing_context: list[str] = Field(default_factory=list)


class KnowledgeSearchOutput(BaseModel):
    sources: list[KnowledgeSource] = Field(default_factory=list)
    grounded_notes: str
    confidence: Confidence = "unknown"
    documentation_gap_note: str | None = None


class ResponseDraftOutput(BaseModel):
    response: str
    status: CrewStatus
    confidence: Confidence = "unknown"
    issue_category: str | None = None
    priority: Priority = "medium"
    sources: list[KnowledgeSource] = Field(default_factory=list)
    escalation_reason: str | None = None


class CrewResult(BaseModel):
    conversation_id: str
    response: str
    status: CrewStatus
    confidence: Confidence = "unknown"
    issue_category: str | None = None
    priority: Priority = "medium"
    sources: list[KnowledgeSource] = Field(default_factory=list)
    agent_outputs: list[dict[str, Any]] = Field(default_factory=list)
    routing_trace: list[dict[str, Any]] = Field(default_factory=list)
    escalation_packet: EscalationPacket | None = None

    @classmethod
    def error(cls, conversation_id: str, message: str) -> "CrewResult":
        return cls(
            conversation_id=conversation_id,
            response=message,
            status="error",
            confidence="unknown",
        )

