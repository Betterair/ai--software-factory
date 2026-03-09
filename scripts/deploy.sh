#!/usr/bin/env bash
set -euo pipefail

cd /opt/ai-software-factory

git pull origin main

docker compose -f docker-compose.prod.yml up -d --build

docker compose -f docker-compose.prod.yml run --rm api alembic -c alembic.ini upgrade head

curl -fsS http://localhost/api/health

echo "Production deploy complete."
