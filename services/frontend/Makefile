.DEFAULT_GOAL := help
COMPOSE ?= docker compose

.PHONY: help config build up down ps logs gates test

help:
	@printf '%s\n' \
		'make config  Valida o Compose do frontend' \
		'make build   Constrói as imagens de execução e testes' \
		'make up      Sobe a interface (API requer backend acessível)' \
		'make ps      Mostra o estado dos containers' \
		'make logs    Acompanha os logs do frontend' \
		'make gates   Executa testes, TypeScript e build' \
		'make test    Executa os mesmos gates' \
		'make down    Encerra o frontend'

config:
	@$(COMPOSE) --profile checks config --quiet

build:
	@$(COMPOSE) --profile checks build

up:
	@$(COMPOSE) up --detach --build --wait

down:
	@$(COMPOSE) --profile checks down

ps:
	@$(COMPOSE) --profile checks ps --all

logs:
	@$(COMPOSE) logs --follow frontend

gates:
	@$(COMPOSE) run --rm --build frontend-gates

test: gates
