from typing import Any, Literal
from uuid import uuid4

from pydantic import BaseModel, Field

from app.crew.schemas import CrewInput, CrewResult, EscalationPacket, KnowledgeSource


class CustomerContext(BaseModel):
    customer_id: str | None = Field(default=None, alias="customerId")
    metadata: dict[str, Any] = Field(default_factory=dict)


class MessageRequest(BaseModel):
    message: str = Field(min_length=1)
    conversation_id: str | None = Field(default=None, alias="conversationId")
    customer_context: CustomerContext = Field(default_factory=CustomerContext, alias="customerContext")

    def to_crew_input(self) -> CrewInput:
        conversation_id = self.conversation_id or str(uuid4())
        return CrewInput(
            conversation_id=conversation_id,
            message_id=str(uuid4()),
            customer_message=self.message,
            conversation_history=[],
            customer_context=self.customer_context.model_dump(by_alias=True),
        )


class EscalationResponse(BaseModel):
    required: bool = False
    reason: str | None = None
    priority: Literal["low", "medium", "high", "urgent"] | None = None


class MessageResponse(BaseModel):
    conversation_id: str = Field(alias="conversationId")
    response: str
    status: Literal["answered", "clarification_needed", "escalated", "error"]
    confidence: Literal["high", "medium", "low", "unknown"]
    sources: list[KnowledgeSource] = Field(default_factory=list)
    escalation: EscalationResponse = Field(default_factory=EscalationResponse)

    @classmethod
    def from_crew_result(cls, result: CrewResult) -> "MessageResponse":
        escalation = EscalationResponse()
        if result.escalation_packet:
            escalation = EscalationResponse(
                required=True,
                reason=result.escalation_packet.reason,
                priority=result.escalation_packet.priority,
            )
        return cls(
            conversationId=result.conversation_id,
            response=result.response,
            status=result.status,
            confidence=result.confidence,
            sources=result.sources,
            escalation=escalation,
        )


__all__ = [
    "CustomerContext",
    "EscalationPacket",
    "EscalationResponse",
    "KnowledgeSource",
    "MessageRequest",
    "MessageResponse",
]

