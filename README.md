# ai-software-factory (Phase 1)

Production-style monorepo foundation for internal systems, CRM/SRM, pipelines, scheduling, AI agents, and dashboards.

## Stack
- Frontend: Next.js (TypeScript)
- Backend: FastAPI
- Database: PostgreSQL
- Reverse Proxy: Nginx
- Runtime: Docker Compose
- CI/CD: GitHub Actions
- Orchestrator: role files + playbooks

## Repository Layout
- `apps/web` - Next.js dashboard shell + placeholders
- `apps/api` - FastAPI API base + auth-ready structure
- `infra/nginx` - Nginx reverse proxy config
- `infra/docker` - container infra placeholders
- `orchestrator` - role instructions and playbooks
- `scripts` - bootstrap/deploy/health checks

## Phase 1 Implemented
- Full monorepo scaffold
- Working Next.js app with:
  - `/` home shell
  - `/dashboard` dashboard shell
  - `/login` login placeholder
  - `/settings` settings placeholder
- Working FastAPI app with:
  - `GET /api/health`
  - `GET /api/ready`
  - `GET /api/version`
- PostgreSQL in compose
- Nginx routes:
  - `/` -> web
  - `/api/*` -> api
- Dockerfiles for `web` and `api`
- Local + production compose files
- CI workflow scaffold
- VPS bootstrap/deploy/health scripts
- Orchestrator role docs + feature delivery playbook

## Local Startup
```bash
cd /Users/marcosfragoso/Documents/ai-software-factory
cp .env.example .env
docker compose up -d --build
```

## Local URLs
- Web direct: `http://localhost:3000`
- API direct: `http://localhost:8000/api/health`
- Gateway (Nginx):
  - `http://localhost/`
  - `http://localhost/api/health`
  - `http://localhost/api/ready`
  - `http://localhost/api/version`

## Useful Commands
```bash
docker compose ps
docker compose logs -f --tail=200
./scripts/health_check.sh
```

## Production Startup (VPS)
```bash
cp .env.example .env
# fill secure values

docker compose -f docker-compose.yml -f docker-compose.prod.yml up -d --build
```

## CI/CD
- `.github/workflows/ci.yml`
  - API lint placeholder + tests
  - web lint + build
  - docker compose config validation
- `.github/workflows/deploy.yml`
  - deploy scaffold using VPS SSH secrets

## Phase 2 (Next)
- Real auth (JWT + RBAC)
- CRM entities (customers, leads)
- Pipeline stages/events
- Appointment workflow base
- Messaging provider abstraction
- Dashboard real data wiring
