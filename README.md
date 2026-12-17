<p align="center">
  <img src="branding/banner.svg" alt="Catraca, eventos e ingressos" width="100%">
</p>

# Catraca

Projeto do MBA em Engenharia de Software com IA da Full Cycle. Catraca reúne publicação de eventos, emissão de ingressos e check-in para pequenos organizadores. O desafio também avalia o processo de desenvolvimento em waves, da especificação à avaliação independente.

**Fase atual — fundação.** O ambiente Python sobe e expõe `/healthz`. A vitrine, as contas de demonstração, o gateway simulado e a API de parceiros entram nas fases de produto.

## Stack

Python 3.13 · FastAPI · Docker Compose · uv · Ruff · pytest · GitHub Actions.

FastAPI fornece a base HTTP. O Docker permite reproduzir o ambiente com os mesmos comandos no desenvolvimento, na CI e na avaliação.

## Como rodar

Use Git e Docker com Compose v2. Execute os comandos na raiz do repositório.

```sh
./project up
curl --fail http://127.0.0.1:8000/healthz
./project gates
./project down
```

O endereço local padrão é `http://127.0.0.1:8000`. Para usar outra porta, execute `CATRACA_PORT=8001 ./project up`. Para isolar clones simultâneos, use valores diferentes de `COMPOSE_PROJECT_NAME` e de porta em cada clone.

## Artefatos do projeto

| Caminho | Conteúdo |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Entrada para Codex e outros agentes, comandos e fluxo MiniBrain. |
| [project](project) | Entrada única para subir, parar e verificar o ambiente. |
| [CI](.github/workflows/ci.yml) | Gates e verificação de subida a cada PR ou atualização da `main`. |
| [branding/](branding/) | Identidade visual da Catraca. |
| [Enunciado](https://plataforma.fullcycle.com.br/courses/a091b0fe-a5c6-4287-a3d3-1ec61defcfd3/430/224/266/conteudos?projeto=70&fase=311) | Regras, formato de entrega e critérios oficiais. |

PRD, especificações, contratos e projeto de arquitetura serão incorporados após a validação da fundação. O clone e os gates dependem somente dos arquivos públicos deste repositório e do Docker.
