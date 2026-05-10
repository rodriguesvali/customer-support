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

## Verification

- Pending until backend scaffold exists.

## Decisions

- Use FastAPI as the backend API framework.
- Use CrewAI as the Application Crew runtime.
- Use PostgreSQL for persistence.
- Use SQLAlchemy for data access.
- Use Alembic for database schema versioning.
- Use `POST /api/messages` as the initial frontend integration endpoint.
- Use local Markdown files as the MVP knowledge base corpus.
- Use synchronous request-response for the MVP.

## Handoff Notes

- When backend implementation begins, scaffold a backend package with FastAPI app entrypoint, Pydantic schemas, SQLAlchemy models, Alembic migrations, CrewAI orchestration, and a local Markdown knowledge base directory.
- Persist conversations, messages, crew responses, knowledge references used, and escalation packets.

## Known Gaps

- Backend package has not been scaffolded yet.
- Initial database schema has not been designed yet.
- Alembic has not been initialized yet.
- Local Markdown knowledge base structure has not been defined yet.
- Escalation confidence thresholds are still open.
