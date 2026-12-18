.DEFAULT_GOAL := help

.PHONY: help config build up down ps logs gates test

help:
	@printf '%s\n' \
		'make config  Valida o Compose' \
		'make build   Constrói as imagens' \
		'make up      Sobe o ambiente e espera a prontidão' \
		'make ps      Mostra o estado dos serviços' \
		'make logs    Acompanha logs. Use SERVICE=backend para filtrar' \
		'make gates   Verifica backend e frontend' \
		'make test    Executa os mesmos gates' \
		'make down    Encerra o ambiente e preserva os dados'

config build up down ps gates:
	@./project $@

test: gates

export SERVICE
logs:
	@if [ -n "$$SERVICE" ]; then ./project logs "$$SERVICE"; else ./project logs; fi
