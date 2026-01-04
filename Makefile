# =========================
# Variables
# =========================
APP_NAME=api
COMPOSE=docker compose
PYTHON=python3

.DEFAULT_GOAL := help

# =========================
# Help
# =========================
help:
	@echo ""
	@echo "Available commands:"
	@echo ""
	@echo "  make build        Build docker images"
	@echo "  make up           Start services"
	@echo "  make down         Stop services"
	@echo "  make restart      Restart services"
	@echo "  make logs         Show app logs"
	@echo "  make shell        Enter app container"
	@echo "  make test         Run tests"
	@echo "  make lint         Run linters"
	@echo "  make clean        Remove containers and volumes"
	@echo ""

# =========================
# Docker
# =========================
build:
	$(COMPOSE) build

up:
	$(COMPOSE) up -d

down:
	$(COMPOSE) down

restart:
	$(COMPOSE) down
	$(COMPOSE) up -d

logs:
	$(COMPOSE) logs -f $(APP_NAME)

shell:
	$(COMPOSE) exec $(APP_NAME) /bin/bash

clean:
	$(COMPOSE) down -v
	docker system prune -f

# =========================
# App Commands
# =========================
test:
	$(COMPOSE) exec $(APP_NAME) pytest -v

lint:
	$(COMPOSE) exec $(APP_NAME) ruff .


