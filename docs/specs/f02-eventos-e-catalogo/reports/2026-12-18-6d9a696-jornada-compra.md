# F02 — avaliação da jornada de compra

**Data da execução** 18/12/2026 · **Revisão Git** `6d9a696987d296273ac6568fe3a95900a88db1f3`

**Resultado** Aprovado o novo item E2E-F02-12 (F02-AC04). Os outros 11 itens P0D do contrato permaneceram sem reavaliação individual nesta execução. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. Checkout detached limpo, PostgreSQL exclusivo e navegador Chromium. Os comandos `./project config`, `./project gates`, `./project down` e `./project e2e` retornaram zero. Os gates passaram com 42 testes de backend, sete de frontend, três do agente e build. Os quatro cenários Playwright passaram em 28,9 s.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `e3f542d7100fa82cffbaccc2a29f4ce38a9117958cc2690cace423afd34c5d53`.

## E2E-F02-12 · F02-AC04

Duas ofertas distintas e publicadas foram selecionadas pela vitrine em sessões anônimas e autenticadas. Cada seleção anônima abriu o login com o UUID correto. Em ambas as seleções autenticadas, a recarga preservou o UUID e exibiu o nome, local, preço e número de vagas esperados para aquele evento.

A leitura anônima de GET /api/events retornou HTTP 200. Os dois registros observados tinham identificadores distintos e somente os seis campos id, name, starts_at, location, price_cents e available_seats. O navegador apresentou “Página não encontrada” e nenhum botão de compra ao abrir rascunho, evento inexistente, identificador inválido e evento cancelado. A disponibilidade foi comprovada pela interface e os campos públicos pela API. A apresentação visual do fuso horário não foi comparada neste ensaio.

## Provas externas

Os arquivos abaixo contêm resultados sanitizados. As referências são relativas ao acervo externo de avaliação.

| Referência | SHA-256 |
|---|---|
| `jornada-independente/resultado.json` | `3ca2f3f3f31e4df094753dc2cf97977a456ee459193f0423715e355020766edf` |
| `jornada-independente/gates.txt` | `884879a286070947a0cbd9be11ba3999b374afabc27f89eca368f65ff59d6663` |
| `jornada-independente/playwright.txt` | `360422c4584e293204a25e91a4234818e63a6436ab281f7376d00e0b9bb254ac` |
| `jornada-independente/catalogo.json` | `e0b4d75024e41242d3157660737c867f46bb063459e76311b4a6465c6754b048` |
| `jornada-independente/detalhes.json` | `92701153f3ddb24d3d5f2a21d7e1169eb46f78ac34aadc2364b60d48e5950dc1` |
