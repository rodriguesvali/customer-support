# Backend

## Scope

- Backend will use FastAPI for the API layer.
- Application Crew will use CrewAI.
- Persistence will use PostgreSQL with SQLAlchemy and Alembic migrations.
- MVP knowledge base will use local Markdown files.
- Initial endpoint will be `POST /api/messages`.
- MVP response behavior will be synchronous request-response.

## Inputs

- `project-context/1.define/backend-architecture.md`
- `project-context/1.define/frontend-integration.md`
- `project-context/1.define/orchestration.md`
- `project-context/1.define/prd.md`
- `project-context/1.define/sad.md`

## Changes

- Backend stack decision recorded: FastAPI with CrewAI.
- Persistence decision recorded: PostgreSQL with SQLAlchemy and Alembic.
- Knowledge base MVP decision recorded: local Markdown files.
- API behavior decision recorded: synchronous request-response.
- Scaffolded `backend/app` as the FastAPI backend package.
- Added `GET /health` and `POST /api/messages` entrypoints.
- Implemented `CustomerSupportCrew` as the backend facade for the CrewAI Application Crew.
- Added CrewAI agent factories for Support Agent, Knowledge Base Agent, and Escalation Agent.
- Configured Support Agent as the hierarchical manager/coordinator and the Knowledge Base/Escalation agents as specialist workers, matching CrewAI's custom manager-agent rule.
- Added CrewAI task configuration for Analyze Customer Inquiry, Search Knowledge Base, Formulate Response, and Escalate If Needed.
- Added structured Pydantic schemas for crew input, task outputs, crew result, knowledge sources, and escalation packets.
- Added `MarkdownKnowledgeBaseSearchTool` for approved local Markdown retrieval.
- Added an MVP local Markdown corpus under `backend/app/knowledge_base/`.
- Added deterministic unit tests for crew construction, crew input mapping, and Markdown search.
- Documented runtime environment variables in `backend/README.md`.
- Set the default Application Crew model to Gemini 3.1 Pro Preview through the LiteLLM model reference `gemini/gemini-3.1-pro-preview`.

## Verification

- `PYTHONPATH=backend python3 -m unittest discover -s backend/tests`
- `PYTHONPATH=backend python3 -m py_compile $(find backend/app -name '*.py' -print)`
- Imported the FastAPI app and confirmed `/health` and `/api/messages` routes.

## Decisions

- Use FastAPI as the backend API framework.
- Use CrewAI as the Application Crew runtime.
- Use PostgreSQL for persistence.
- Use SQLAlchemy for data access.
- Use Alembic for database schema versioning.
- Use `POST /api/messages` as the initial frontend integration endpoint.
- Use local Markdown files as the MVP knowledge base corpus.
- Use synchronous request-response for the MVP.
- Keep Application Crew invocation behind the FastAPI boundary.
- Use a custom Support Agent manager for CrewAI hierarchical orchestration. CrewAI does not allow the custom manager agent to also appear in the worker `agents` list, so the worker list contains Knowledge Base Agent and Escalation Agent while Support Agent manages the crew and owns support tasks.
- Use Gemini 3.1 Pro Preview as the default Application Crew model while keeping `CUSTOMER_SUPPORT_CREW_MODEL` available as an environment override.
- Keep the Markdown knowledge tool intentionally local and source-limited for MVP groundedness.

## Handoff Notes

- Backend package entrypoint: `backend/app/main.py`.
- Crew facade: `backend/app/crew/orchestration.py`.
- Agent factories: `backend/app/crew/agents.py`.
- Task configuration: `backend/app/crew/tasks.py`.
- Markdown search tool: `backend/app/crew/tools.py`.
- Runtime config: `backend/app/config.py`.
- API schemas: `backend/app/schemas.py`.
- Tests: `backend/tests/test_application_crew.py`.
- Run the API locally with `PYTHONPATH=backend uvicorn app.main:app --reload`.
- Persist conversations, messages, crew responses, knowledge references used, and escalation packets.

## Known Gaps

- Initial database schema has not been designed yet.
- Alembic has not been initialized yet.
- Escalation confidence thresholds are still open.
- `POST /api/messages` invokes the crew but does not yet persist conversation state.
- Crew kickoff requires runtime Gemini/API provider credentials; tests intentionally avoid LLM calls.
- Crew result parsing accepts structured JSON when returned and falls back to raw text otherwise; stricter guardrails should be added during API hardening.
