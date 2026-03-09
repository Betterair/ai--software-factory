.PHONY: up down build logs ps test fmt

up:
	docker compose up -d --build

down:
	docker compose down

build:
	docker compose build

logs:
	docker compose logs -f --tail=200

ps:
	docker compose ps

test:
	docker compose run --rm api pytest -q

fmt:
	docker compose run --rm api ruff check .
