.DEFAULT_GOAL := help

SERVICE_DIR := $(dir $(abspath $(lastword $(MAKEFILE_LIST))))
COMPOSE := docker compose --project-directory "$(SERVICE_DIR)" -f "$(SERVICE_DIR)compose.yaml"

.PHONY: help config build up down ps logs gates test

help:
	@printf '%s\n' \
		'make config  Valida o Compose do backend' \
		'make build   Constrói as imagens do serviço' \
		'make up      Sobe o backend e espera a prontidão' \
		'make ps      Mostra o estado dos serviços' \
		'make logs    Acompanha logs. Use SERVICE=backend para filtrar' \
		'make gates   Executa lint, formato e testes com banco isolado' \
		'make test    Executa os mesmos gates' \
		'make down    Encerra o ambiente e preserva os dados'

config:
	@$(COMPOSE) --profile checks config --quiet

build:
	@$(COMPOSE) --profile checks build

up:
	@$(COMPOSE) up --detach --build --wait

down:
	@$(COMPOSE) --profile checks down --remove-orphans

ps:
	@$(COMPOSE) --profile checks ps --all

export SERVICE
logs:
	@if [ -n "$$SERVICE" ]; then $(COMPOSE) --profile checks logs --follow "$$SERVICE"; else $(COMPOSE) --profile checks logs --follow; fi

gates:
	@$(COMPOSE) run --rm --build gates

test: gates
