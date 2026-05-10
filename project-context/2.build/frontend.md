# Frontend

## Scope

- Frontend will use Angular with PrimeNG.
- The initial UI should support a customer support conversation flow that submits messages through the backend API and displays the Application Crew response.

## Inputs

- `project-context/1.define/frontend-integration.md`
- `project-context/1.define/prd.md`
- `project-context/1.define/sad.md`

## Changes

- Frontend stack decision recorded: Angular with PrimeNG.
- Scaffolded an Angular 21 standalone frontend in `frontend/`.
- Added PrimeNG, PrimeIcons, Angular CDK, and PrimeUI theme dependencies.
- Configured PrimeNG with the Aura theme in `src/app/app.config.ts`.
- Added an Angular API service for `POST /api/messages` in `src/app/support-api.ts`.
- Added a development proxy from `/api` and `/health` to `http://localhost:8000`.
- Replaced the Angular starter page with a customer support conversation console.
- Added local conversation state, customer message composer, reset action, loading state, error state, status tags, source display, confidence/priority display, and escalation notices.
- Added customer context input for optional Customer ID.
- Configured the app start script to use the backend proxy.

## Verification

- `npm install`
- `npm run build`

## Decisions

- Use PrimeNG as the primary UI component library.
- Use Angular as the frontend framework.
- Use local development port `4200`.
- Use a relative `/api/messages` URL from the frontend and rely on the Angular development proxy for local backend routing.
- Keep the first screen as the usable support conversation experience rather than a landing page.
- Keep source references and escalation details visible in the conversation when returned by the API.
- Use `Ctrl+Enter` or `Cmd+Enter` as a send shortcut in the composer.

## Handoff Notes

- Frontend entrypoint: `frontend/src/app/app.ts`.
- Template and interaction surface: `frontend/src/app/app.html`.
- Styling: `frontend/src/app/app.css` and `frontend/src/styles.css`.
- API client and response types: `frontend/src/app/support-api.ts`.
- Local proxy: `frontend/proxy.conf.json`.
- Run locally with `cd frontend && npm start`.
- The backend should be running on port `8000` for successful crew responses.

## Known Gaps

- No frontend test suite has been added yet; verification is currently a production build.
- The UI expects the backend response shape documented in `project-context/1.define/frontend-integration.md`.
- Actual crew responses require backend model/provider runtime configuration.
