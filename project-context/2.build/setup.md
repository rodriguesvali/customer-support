# Setup

## Scope

- Review and adapt the copied dev container for the CustomerSupport project.

## Inputs

- `.devcontainer/devcontainer.json`
- `.devcontainer/docker-compose.yml`
- `.devcontainer/Dockerfile`
- `.devcontainer/post-create.sh`
- `.devcontainer/requirements-bootstrap.txt`
- Current Define artifacts for CustomerSupport.

## Changes

- Renamed the dev container from the copied project identity to CustomerSupport.
- Updated workspace paths to `/workspace/customer-support`.
- Updated PostgreSQL database, user, password, healthcheck, and `DATABASE_URL` to `customer_support`.
- Re-enabled Angular CLI and PrimeNG MCP setup after the frontend stack was selected.
- Made backend bootstrap conditional so container creation does not fail before `backend/` exists.
- Made root `npm install` conditional so it only runs after a `package.json` exists.
- Restored Angular development port `4200` and labeled it for the Angular PrimeNG frontend.
- Confirmed bootstrap Python dependencies align with the approved backend stack: FastAPI, CrewAI, PostgreSQL driver, SQLAlchemy, Alembic, and Uvicorn.

## Verification

- `python3 -m json.tool .devcontainer/devcontainer.json`
- `python3 -m json.tool .devcontainer/devcontainer-lock.json`
- `bash -n .devcontainer/post-create.sh`
- `docker compose -f .devcontainer/docker-compose.yml config`
- Searched for copied project identifiers and framework-specific leftovers.

## Decisions

- Keep a Python 3.12 base image with Node feature support for a likely API plus frontend workflow.
- Use Angular with PrimeNG for the frontend.
- Install Angular CLI globally in the dev container.
- Install PrimeNG MCP support in the dev container for PrimeNG-oriented implementation assistance.
- Use FastAPI with CrewAI for the backend.
- Use PostgreSQL with SQLAlchemy and Alembic for persistence and database versioning.
- Keep bootstrap Python dependencies for the approved API/Crew stack, but do not require an application package to exist yet.

## Handoff Notes

- The dev container should now open before application code exists.
- Once the backend framework is selected, update backend-specific commands accordingly.

## Known Gaps

- Backend package layout is still undecided.
- No container build was run in this review.
