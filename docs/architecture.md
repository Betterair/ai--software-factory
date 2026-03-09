# Architecture

- `apps/web`: Next.js UI/dashboard starter.
- `apps/api`: FastAPI service layer.
- `infra/nginx`: reverse proxy routing web + api.
- `orchestrator`: role instructions and playbooks.
- `scripts`: deploy/bootstrap/health scripts.

## Runtime
- Local and production via Docker Compose.
- PostgreSQL is system of record.
- Nginx terminates edge traffic and routes `/api/*` to FastAPI.
