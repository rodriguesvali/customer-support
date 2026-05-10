from functools import lru_cache
import os
from pathlib import Path

from dotenv import load_dotenv
from pydantic import Field
from pydantic import BaseModel

DEFAULT_CREW_MODEL = "gemini/gemini-3.1-pro-preview"
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")


class Settings(BaseModel):
    """Runtime settings for the CustomerSupport backend."""

    crew_model: str | None = Field(
        default=DEFAULT_CREW_MODEL,
        description="CrewAI/LiteLLM model reference used by the application crew.",
    )
    crew_temperature: float = 0.2
    crew_verbose: bool = False
    crew_max_iter: int = 5
    crew_max_execution_time: int = 60
    knowledge_base_path: Path = Field(
        default=Path(__file__).resolve().parent / "knowledge_base",
        description="Directory containing approved Markdown files for MVP retrieval.",
    )


@lru_cache
def get_settings() -> Settings:
    return Settings(
        crew_model=os.getenv("CUSTOMER_SUPPORT_CREW_MODEL") or DEFAULT_CREW_MODEL,
        crew_temperature=float(os.getenv("CUSTOMER_SUPPORT_CREW_TEMPERATURE", "0.2")),
        crew_verbose=os.getenv("CUSTOMER_SUPPORT_CREW_VERBOSE", "false").lower() == "true",
        crew_max_iter=int(os.getenv("CUSTOMER_SUPPORT_CREW_MAX_ITER", "5")),
        crew_max_execution_time=int(os.getenv("CUSTOMER_SUPPORT_CREW_MAX_EXECUTION_TIME", "60")),
        knowledge_base_path=Path(
            os.getenv(
                "CUSTOMER_SUPPORT_KNOWLEDGE_BASE_PATH",
                str(Path(__file__).resolve().parent / "knowledge_base"),
            )
        ),
    )
