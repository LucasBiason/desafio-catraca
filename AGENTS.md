# Catraca

A Catraca gerencia eventos, ingressos e controle de entrada. O [PRD](docs/prd/index.md) reúne as regras do produto, as dependências e o roteiro de homologação.

## Comandos do projeto

- `./project up` sobe o ambiente local e espera o health check.
- `./project down` encerra o ambiente deste checkout.
- `./project gates` roda lint, formatação e testes no Docker.

A aplicação usa Python e FastAPI em `catraca/`, com testes em `tests/`. Rode os comandos acima pelo Docker. As orientações de Python, FastAPI e pytest regem a stack. Os exemplos de outras stacks nos guias transversais são ilustrativos.

## Fluxo SDD

PRD e especificações são produzidos por um agente em sessão separada da coordenação.

1. Use `sdd-prd` para mapear R01–R13, definir o que cada feature fornece e consome e organizar as waves. Cada dependência exige um critério de integração.
2. Use `sdd-spec` com contrato por feature. Mapeie cada critério do PRD a pelo menos uma verificação observável. Registre as decisões que atravessam features com `sdd-design-docs`.
3. Use `sdd-implement` nas branches de cada feature. Preserve uma wave de duas ou mais branches com trabalho sobreposto e PRs rastreáveis. Cada fase exige validação do responsável pelo produto antes de avançar.
4. Use `sdd-evaluate` em sessão independente, com acesso ao contrato e à revisão avaliada. Use `sdd-codereview` e `sdd-fix-runner` para tratar achados.
5. Use `sdd-delivery` para revisão final, gates e preparação dos PRs. Commits usam apenas a autoria do mantenedor. A verificação final executa o fluxo de homologação em clone limpo de `main`.

## Mapa dos artefatos

O [README](README.md) descreve o ambiente e o estado do projeto. O PRD está em `docs/prd/`. As especificações e decisões de arquitetura entram em `docs/specs/` e `docs/design/`. As skills e diretrizes ficam em `.harness/`. As entradas de cada cliente em `.agents/`, `.claude/` e `.gemini/` apontam para as mesmas skills.

Use dados fictícios. Mantenha credenciais, logs brutos e materiais internos fora do repositório público. Defina o destino dos relatórios de homologação e do estado por feature antes da primeira avaliação formal.
