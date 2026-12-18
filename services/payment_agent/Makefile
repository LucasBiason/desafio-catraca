.DEFAULT_GOAL := help

.PHONY: help config build up down ps logs gates test

help:
	@printf '%s\n' 'make config|build|up|down|ps|logs|gates|test'

config:
	@docker compose --profile checks config --quiet

build:
	@docker compose --profile checks build

up:
	@docker compose up --detach --build --wait

down:
	@docker compose --profile checks down --remove-orphans

ps:
	@docker compose --profile checks ps --all

logs:
	@docker compose logs --follow agent

gates test:
	@docker compose run --rm --build agent-gates
