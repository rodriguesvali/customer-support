from fastapi import FastAPI

from app.config import get_settings
from app.crew.orchestration import CustomerSupportCrew
from app.schemas import MessageRequest, MessageResponse

app = FastAPI(title="CustomerSupport API")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/api/messages", response_model=MessageResponse)
def create_message(request: MessageRequest) -> MessageResponse:
    crew = CustomerSupportCrew.from_settings(get_settings())
    result = crew.process_message(request.to_crew_input())
    return MessageResponse.from_crew_result(result)

