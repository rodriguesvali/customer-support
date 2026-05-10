# CustomerSupport Backend

FastAPI backend for the CustomerSupport Application Crew.

## Runtime Configuration

- `CUSTOMER_SUPPORT_CREW_MODEL`: optional CrewAI/LiteLLM model reference.
- `CUSTOMER_SUPPORT_CREW_TEMPERATURE`: model temperature.
- `CUSTOMER_SUPPORT_CREW_VERBOSE`: enables CrewAI verbose logging.
- `CUSTOMER_SUPPORT_CREW_MAX_ITER`: per-agent iteration limit.
- `CUSTOMER_SUPPORT_CREW_MAX_EXECUTION_TIME`: per-agent execution limit in seconds.
- `CUSTOMER_SUPPORT_KNOWLEDGE_BASE_PATH`: approved local Markdown corpus path.

Do not commit model provider API keys or secret values.

## Local Commands

```bash
PYTHONPATH=backend python3 -m unittest discover -s backend/tests
PYTHONPATH=backend uvicorn app.main:app --reload --port 8001
```
