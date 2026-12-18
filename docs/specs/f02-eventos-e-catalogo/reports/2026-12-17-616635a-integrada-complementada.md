# F02 — avaliação integrada complementada

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 11 aprovados entre 11 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A consolidação reúne as avaliações independentes da candidata, os ensaios complementares de F01/F04 e F02/F03 e a reavaliação de gestão de F05.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `1017c9fd9ede04d195c2b3bd2f2690fcb119c874e44e052390d63ba6673425c1`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

Na primeira execução visual, o seletor para a mensagem de recusa de B expirou (P02). O ensaio corrigido confirmou HTTP 404, ausência de dados privados e o mesmo texto apresentado para um ID inexistente (P03).

A [avaliação integrada inicial](2026-12-17-616635a-integrada-inicial.md) conserva os resultados anteriores à complementação.

## Resultados por item

### E2E-F02-01 · F02-AC01

**Aprovado.** Criação e edição com cada campo ausente, passado, lotação zero/fracionária e precisão/preço inválidos devolveram 422; snapshot íntegro após cada recusa. Um evento com capacidade dois a 10000 centavos.

Provas externas: P04, P05, P06.

### E2E-F02-02 · F02-AC02

**Aprovado.** Rascunho excluído dos dois catálogos e venda recusada. Publicado disponível nos dois e aceita compra. Esgotado permaneceu listado e recusou venda; cancelado saiu dos dois.

Provas externas: P07, P04, P08, P09, P10.

### E2E-F02-03 · F02-AC03

**Aprovado.** Dois links distintos copiados da lista de gestão, saída, novo login e recarga de ambos no navegador. Nomes e estados publicado/rascunho persistiram.

Provas externas: P03, P07, P11, P05, P09, P12, P13.

### E2E-F02-04 · F02-SEC01

**Aprovado.** B viu a oferta pública e não a encontrou em sua gestão; leitura/edição/publicação da propriedade de A responderam 404 com CSRF válido. SPA genérica; snapshot de A intacto.

Provas externas: P04, P03, P05, P14, P15.

### E2E-F02-05 · NFR03-AC01

**Aprovado.** Seed, configuração distribuída, chave de parceiro e README conferidos contra três identidades fictícias e serviços isolados.

Provas externas: P16, P17, P18.

### E2E-F02-06 · NFR03-AC02

**Aprovado.** Cadastro com nome, e-mail e senha, compras web e parceira e igualdade exata dos campos das respostas e da consulta.

Provas externas: P04, P07, P19, P20, P21.

### E2E-F02-07 · NFR03-AC03

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético.

Provas externas: P16, P04, P20, P22.

### E2E-F02-08 · NFR03-AC04

**Aprovado.** Seleção de distribuição e evidências de homologação inspecionada: nomes protegidos/logs, assinaturas usuais, números sintéticos e chave nas saídas.

Provas externas: P23, P16, P17.

### E2E-F02-09 · F02-AC02

**Aprovado.** Evento com duas vagas a R$ 100, rascunho recusado, duas compras confirmadas. Redução para uma recusada sem mudança e edição para três vagas a R$ 150 permitiu nova venda. Preços por ingresso 10000,10000,15000 e receita 35000.

Provas externas: P07, P04, P24, P08.

### E2E-F02-10 · F02-AC02

**Aprovado.** Rascunho ausente na API web e parceira. Publicado com igualdade de ID, instante UTC e preço em centavos; cancelado ausente nos dois catálogos.

Provas externas: P07, P04, P08.

### E2E-F02-11 · F02-AC03

**Aprovado.** URL do mesmo ID ainda respondeu como cancelado após publicação e cancelamento, edição/republicação 409, compra parceira 404 com error event_not_available e zero vagas.

Provas externas: P03, P07, P11, P08.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `sdd-v1-integrada.json` | `495191bb4722aee962785fd366dc99fb9f90b70d1f07c5804430c89477492ebb` |
| P02 | `integracao-evaluate/ui-primeira.json` | `4027419a5c404a60bd622e67ffcd3d287157927733186bdcabf16f715b0dca70` |
| P03 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P04 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P05 | `completa-f02-f03/f02-http.json` | `a64f3cb5f3e1d479d27702922611b428e3f222369ebe84fb47c7fbcc5eb5bb9c` |
| P06 | `completa-f02-f03/draft.png` | `8c485078afd32fc53a3fbba4cd5d2022e32b6c600db5fa84e4bf5e99733ac0a8` |
| P07 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P08 | `completa-f02-f03/composed-http.json` | `b6a87ea4318396b189aa5eb0c5fd7274150bb6e10bfd0a4eed3a700897a07383` |
| P09 | `completa-f02-f03/links.json` | `54f7ee15d099b98ae7f8d716a06f63b4818df3f463ca09c4998b0cafe67b1457` |
| P10 | `completa-f02-f03/sold-out.png` | `5ecd591ad3187bd4f9603093571e4b0ed9729cb8fd6e60c478c1aafa3dbfe850` |
| P11 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P12 | `completa-f02-f03/link-restored-0.png` | `48d76e9e95eb61d480c7247e0b77fceed442bdd98e73ce167ce13ab7f3734198` |
| P13 | `completa-f02-f03/link-restored-1.png` | `d89c243cff3cc1301105ce964dc8889f6341c98d05cf8fe7b89013f2800553e2` |
| P14 | `completa-f02-f03/f02-ui.json` | `a8b6ef16f8ffd58802679f213c625b9eb9abb46aa73c5ac6a44561ddc6e43c33` |
| P15 | `completa-f02-f03/other-owner.png` | `d58fcdeb9be08147e1be86cda449f42fdd50195e02b7602ad113eb37f5b86190` |
| P16 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P17 | `completa-f01-f04/auditoria.json` | `f8353d58fb5b979c90d72f42d8415d78f63e00849097d36ce6a283edd3fbc1d1` |
| P18 | `completa-f01-f04/boot.json` | `42fcc4ec02c058fa289d1c55a6ff17c30d1cb56e7119d9b241e220e114bff09b` |
| P19 | `completa-f01-f04/cadastro.png` | `7a05bc480177f73d5cbb8d24c74d54bb866ac17567268f05f44ba00b6a779fbb` |
| P20 | `completa-f01-f04/http-telas.json` | `80f1a068f873495e23b326be7ac1b6df48146b169b8c4af018fbf3ad2e7743fb` |
| P21 | `completa-f01-f04/five.json` | `5a8e83142dcd9c4fba6bd80a6d1d7810e3791b37746a557306a698d9b7640ea2` |
| P22 | `completa-f01-f04/compra-ui.json` | `fa9a57d43e254a08996cd4981ee109cd6c1ccd0ba48e55a15c3c357929ef8180` |
| P23 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
| P24 | `completa-f02-f03/composition.json` | `0e637f453bf7025f0d99ba52ef4856a5be8f3851fa27417be1be0c9edade1f9a` |
