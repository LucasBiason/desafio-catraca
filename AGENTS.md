# Catraca

Desafio técnico da Full Cycle sobre eventos, ingressos e desenvolvimento em modo agente. Use o [enunciado oficial](https://plataforma.fullcycle.com.br/courses/a091b0fe-a5c6-4287-a3d3-1ec61defcfd3/430/224/266/conteudos?projeto=70&fase=311) para resolver requisitos.

## Comandos do projeto

- `./project up` sobe o ambiente local e espera o health check.
- `./project down` encerra o ambiente deste checkout.
- `./project gates` roda lint, formatação e testes no Docker.

## Fluxo MiniBrain

1. Use `sdd-prd` para mapear R01–R13, definir o que cada feature fornece e consome e organizar as waves. Cada dependência exige um critério de integração.
2. Use `sdd-spec` com contrato por feature. Mapeie cada critério do PRD a pelo menos uma verificação observável. Registre as decisões que atravessam features com `sdd-design-docs`.
3. Use `sdd-implement` nas branches de cada feature. Preserve uma wave de duas ou mais branches com trabalho sobreposto e PRs rastreáveis. Lucas valida cada fase antes de avançar.
4. Use `sdd-evaluate` em sessão independente, com acesso ao contrato e à revisão avaliada. Use `sdd-codereview` e `sdd-fix-runner` para tratar achados.
5. Use `sdd-delivery` para revisão final, gates e preparação dos PRs. Commits em nome de Lucas usam apenas sua autoria. A verificação final usa clone limpo de `main` e o fluxo oficial.

## Mapa dos artefatos

O [README](README.md) descreve o ambiente e o estado do projeto. Os caminhos canônicos do MiniBrain são `docs/prd/`, `docs/specs/` e `docs/design/`. Eles começam a ser preenchidos na fase de produto. A instalação local guarda as skills e guidelines em `.harness/`.

Use dados fictícios. Mantenha credenciais, logs brutos e materiais internos fora do repositório público. A localização e o formato dos relatórios obrigatórios da Full Cycle e do estado por feature serão definidos antes da primeira avaliação formal.
