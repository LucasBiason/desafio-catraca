# F03 — avaliação da jornada de compra

**Data da execução** 18/12/2026 · **Revisão Git** `6d9a696987d296273ac6568fe3a95900a88db1f3`

**Resultado** Aprovado o novo item E2E-JORNADA-01 (F03-AC07). Os outros 18 itens P0D do contrato permaneceram sem reavaliação individual nesta execução. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. Checkout detached limpo, PostgreSQL exclusivo e navegador Chromium. Os comandos `./project config`, `./project gates`, `./project down` e `./project e2e` retornaram zero. Os gates passaram com 42 testes de backend, sete de frontend, três do agente e build. Os quatro cenários Playwright passaram em 28,9 s.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `79e19e00502d1889544b529a0836058bafd1d302e06fefdb3fbbe657d34bab97`.

## E2E-JORNADA-01 · F03-AC07

Uma participante existente e outra recém-cadastrada chegaram ao detalhe do UUID selecionado após o login. O cadastro deixou a sessão anônima até a autenticação. Cada compra levou ao histórico, onde o ingresso do respectivo evento apareceu confirmado. Uma consulta de cardinalidade no PostgreSQL encontrou exatamente um ingresso em cada um dos dois eventos.

Sem sessão, a compra direta retornou 401. Como organizador, a chamada retornou 403 e o detalhe omitiu o botão de compra. A gestão mostrou zero confirmados, zero pendentes e a vaga preservada. A perda de sessão foi simulada removendo os cookies antes da compra. O navegador retornou ao login com o destino correto e o campo de cartão estava vazio após autenticar novamente.

Um segundo comprador manteve o formulário aberto enquanto a última vaga foi ocupada. Ao enviar, a interface exibiu “Ingressos esgotados” e retirou o botão. A compra direta no mesmo evento esgotado retornou 409. O teste verificou a mensagem no envio do formulário e o código HTTP em uma requisição subsequente.

## Provas externas

Os arquivos abaixo contêm resultados sanitizados. As referências são relativas ao acervo externo de avaliação.

| Referência | SHA-256 |
|---|---|
| `jornada-independente/resultado.json` | `3ca2f3f3f31e4df094753dc2cf97977a456ee459193f0423715e355020766edf` |
| `jornada-independente/gates.txt` | `884879a286070947a0cbd9be11ba3999b374afabc27f89eca368f65ff59d6663` |
| `jornada-independente/playwright.txt` | `360422c4584e293204a25e91a4234818e63a6436ab281f7376d00e0b9bb254ac` |
| `jornada-independente/cardinalidade.json` | `8717c2da6342934c4706908fb95ef7bea36d340421a776711642bb574460be30` |
