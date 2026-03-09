.PHONY: dev-up dev-down dev-logs dev-migrate dev-seed prod-deploy prod-logs prod-migrate prod-shell-api prod-shell-db

dev-up:
	docker compose up -d --build

dev-down:
	docker compose down

dev-logs:
	docker compose logs -f --tail=200

dev-migrate:
	docker compose run --rm api alembic -c alembic.ini upgrade head

dev-seed:
	docker compose run --rm api python scripts/seed_pipeline_stages.py

# Set VPS_SSH, default placeholder below (example: export VPS_SSH=root@your-vps)
VPS_SSH ?= root@your-vps

prod-deploy:
	ssh $(VPS_SSH) 'cd /opt/ai-software-factory && ./scripts/deploy.sh'

prod-logs:
	ssh $(VPS_SSH) 'cd /opt/ai-software-factory && docker compose -f docker-compose.prod.yml logs -f --tail=200'

prod-migrate:
	ssh $(VPS_SSH) 'cd /opt/ai-software-factory && docker compose -f docker-compose.prod.yml run --rm api alembic -c alembic.ini upgrade head'

prod-shell-api:
	ssh $(VPS_SSH) 'cd /opt/ai-software-factory && docker compose -f docker-compose.prod.yml exec api sh'

prod-shell-db:
	ssh $(VPS_SSH) 'cd /opt/ai-software-factory && docker compose -f docker-compose.prod.yml exec db sh'
