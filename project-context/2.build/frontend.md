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

## Verification

- Pending until frontend scaffold exists.

## Decisions

- Use PrimeNG as the primary UI component library.
- Use Angular as the frontend framework.
- Use local development port `4200`.

## Handoff Notes

- When frontend implementation begins, scaffold an Angular application and install PrimeNG project dependencies in the app package.
- Prefer PrimeNG components for message input, conversation display, loading state, error state, and escalation/status indicators.

## Known Gaps

- Angular app has not been scaffolded yet.
- PrimeNG package has not been added to an application package yet.
- Backend API framework and endpoint path are still undecided.
