# ai-software-factory

Production-style monorepo for internal systems, CRM/SRM, pipelines, scheduling, AI agents, and dashboards.

## Stack
- Frontend: Next.js (TypeScript)
- Backend: FastAPI + SQLAlchemy + Alembic
- Database: PostgreSQL
- Reverse Proxy: Nginx
- Runtime: Docker Compose
- CI/CD: GitHub Actions

## Phase 1 + Phase 2 Implemented
- Phase 1 scaffold with web/api/db/nginx
- Phase 2 CRM + Pipeline domains:
  - Customers
  - Leads
  - Pipeline (stages/entries/events)
- Backend endpoints under `/api`
- Frontend pages:
  - `/dashboard`
  - `/leads`
  - `/pipeline`
  - `/login` (placeholder)
  - `/settings` (placeholder)

## Local Startup
```bash
cd /Users/marcosfragoso/Documents/ai-software-factory
cp .env.example .env
docker compose up -d --build
```

## Local URLs
- Web: `http://localhost:3000`
- API via gateway: `http://localhost/api/health`
- API direct: `http://localhost:8000/api/health`

## API Endpoints (Phase 2)
- `GET /api/customers`
- `GET /api/customers/{id}`
- `POST /api/customers`
- `PATCH /api/customers/{id}`

- `GET /api/leads`
- `GET /api/leads/{id}`
- `POST /api/leads`
- `PATCH /api/leads/{id}`

- `GET /api/pipeline/stages`
- `GET /api/pipeline/board`
- `POST /api/pipeline/move`

## Alembic Migration Flow
```bash
# run migrations
docker compose run --rm api alembic -c alembic.ini upgrade head

# create a new migration later
docker compose run --rm api alembic -c alembic.ini revision -m "describe change"

# apply migration
docker compose run --rm api alembic -c alembic.ini upgrade head
```

## Seed Default Pipeline Stages (idempotent)
```bash
docker compose run --rm api python scripts/seed_pipeline_stages.py
```

## Test
```bash
docker compose run --rm api python -m pytest -q tests
```

## Health Check
```bash
./scripts/health_check.sh
```

## Notes for Phase 3
- Real auth + RBAC dependency injection
- Estimate and Job domains
- Scheduling/dispatch workflows
- Messaging integrations
- Dashboard KPI widgets from live data
