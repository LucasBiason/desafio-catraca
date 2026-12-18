# Catraca

A Catraca gerencia eventos, ingressos e controle de entrada. O [PRD](docs/prd/index.md) reúne as regras do produto, as dependências e o roteiro de homologação.

## Comandos do projeto

- `./project up` prepara o banco e sobe o cluster descrito em `infra/compose.yaml`.
- `./project gates` roda as verificações do Backend, Frontend e Agente em Docker.
- `./project e2e` roda as jornadas de QA Playwright em um ambiente descartável, com volume próprio.
- `./project down` encerra os serviços e preserva o volume local.
- Use `./project config`, `./project ps` e `./project logs backend` para inspecionar o ambiente.

O backend Python/FastAPI fica em `services/backend/catraca/`, o frontend React/TypeScript em `services/frontend/` e o simulador em `services/payment_agent/`. O diretório `services/` reúne os microsserviços. Cada serviço tem Dockerfile, entrypoint, Compose, Makefile, dependências e testes próprios. Os testes de integração ponta a ponta entre serviços ficam exclusivamente em `tests/e2e/`. Execute `make up` ou `make gates` dentro do serviço para a operação independente. O backend controla sessão, autorização e persistência. A interface segue os tokens e padrões de interação do Synapse UI e consome a API pela mesma origem.

## Fluxo SDD

PRD e especificações são produzidos por um agente em sessão separada da coordenação.

1. Use `sdd-prd` para mapear R01–R13, definir o que cada feature fornece e consome e organizar as waves. Cada dependência exige um critério de integração.
2. Use `sdd-spec` com contrato por feature. Mapeie cada critério do PRD a pelo menos uma verificação observável. Registre as decisões que atravessam features com `sdd-design-docs`.
3. Use `sdd-implement` nas branches de cada feature. Preserve uma wave de duas ou mais branches com trabalho sobreposto e PRs rastreáveis. Cada fase exige validação do responsável pelo produto antes de avançar.
4. Use `sdd-evaluate` em sessão independente, com acesso ao contrato e à revisão avaliada. Use `sdd-codereview` e `sdd-fix-runner` para tratar achados.
5. Use `sdd-delivery` para revisão final, gates e preparação dos PRs. Commits usam apenas a autoria do mantenedor. A verificação final executa o fluxo de homologação em clone limpo de `main`.

## Mapa dos artefatos

O [README](README.md) descreve o ambiente. O [estado do projeto](docs/project-state.json) aponta para as avaliações por revisão. O PRD está em `docs/prd/`. As especificações e decisões de arquitetura entram em `docs/specs/` e `docs/design/`. As skills e diretrizes ficam em `.harness/`. As entradas de cada cliente em `.agents/`, `.claude/` e `.gemini/` apontam para as mesmas skills.

Use dados fictícios. Mantenha credenciais, logs brutos e materiais internos fora do repositório público. Defina o destino dos relatórios de homologação e do estado por feature antes da primeira avaliação formal.
