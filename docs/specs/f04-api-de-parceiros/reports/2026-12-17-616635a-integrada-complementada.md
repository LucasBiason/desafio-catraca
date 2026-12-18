# F04 — avaliação integrada complementada

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 14 aprovados entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A consolidação reúne as avaliações independentes da candidata, os ensaios complementares de F01/F04 e F02/F03 e a reavaliação de gestão de F05.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `0901b07d64853b271f81521cc8c229ded67059d1396d38ce267da1d4580bfe71`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

A [avaliação integrada inicial](2026-12-17-616635a-integrada-inicial.md) conserva os resultados anteriores à complementação.

## Resultados por item

### API-PARCEIROS-01 · F04-AC01

**Aprovado.** Sem chave e com chave errada, inclusive IDs e POSTs inválidos: oito respostas 401 unauthorized, nenhuma venda.

Provas externas: P02, P03.

### API-PARCEIROS-02 · F04-AC02

**Aprovado.** Ciclo do mesmo evento futuro a 10000 centavos e duas vagas nos dois catálogos: oculto em rascunho, vagas 2/1/0, oculto após cancelar.

Provas externas: P02, P04, P03, P05, P06, P07, P08.

### API-PARCEIROS-03 · F04-AC03

**Aprovado.** Validação de corpo antecedeu disponibilidade e esgotamento (422,404,409), compras elegíveis 202 com três campos e contagem esperada no banco.

Provas externas: P02, P04, P03.

### API-PARCEIROS-04 · F04-AC04

**Aprovado.** Comparação exata de todos os campos e tipos nos dois canais, cinco estados de ingresso e checkedIn histórico; 404 ticket_not_found para ID ausente.

Provas externas: P04, P09, P10, P03.

### E2E-PARCEIROS-05 · F04-AC05

**Aprovado.** Duas rajadas HTTP 30/5 em eventos distintos: em cada uma cinco aceites e 25 respostas exatamente 409 com o objeto error=sold_out, cinco confirmados e zero vagas em menos de 4 s.

Provas externas: P04, P11.

### E2E-PARCEIROS-06 · F04-SEC01

**Aprovado.** Sucesso e falhas exercitados com chave e cartões reconhecíveis; nenhuma ocorrência em respostas e diagnósticos.

Provas externas: P12, P03.

### E2E-PARCEIROS-07 · NFR02-AC01

**Aprovado.** Cada rajada independente de 30 para 5 vagas produziu cinco 202, 25 conflitos e cinco confirmados até dez segundos.

Provas externas: P04, P13.

### E2E-PARCEIROS-08 · NFR02-AC02

**Aprovado.** Uma barreira sincronizou os dois canais: um 202 e um 409; as duas listagens tiveram zero vagas.

Provas externas: P04, P13.

### E2E-PARCEIROS-09 · NFR02-AC03

**Aprovado.** Cinco respostas pendentes e destinos esperados; tempos observados pela API e pelo PostgreSQL: rápidos entre 3,048 e 3,277 s; lentos 35,126 e 35,139 s.

Provas externas: P04, P12, P13, P14.

### E2E-PARCEIROS-10 · NFR02-AC04

**Aprovado.** Em até dez segundos e após 45 s: refunded/cancelled, zero vagas e receita.

Provas externas: P04, P09, P13, P15.

### E2E-PARCEIROS-11 · NFR03-AC01

**Aprovado.** Seed, configuração distribuída, chave de parceiro e README conferidos contra três identidades fictícias e serviços isolados.

Provas externas: P12, P16, P17.

### E2E-PARCEIROS-12 · NFR03-AC02

**Aprovado.** Cadastro com nome, e-mail e senha, compras web e parceira e igualdade exata dos campos das respostas e da consulta.

Provas externas: P02, P04, P18, P03, P10.

### E2E-PARCEIROS-13 · NFR03-AC03

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético.

Provas externas: P12, P02, P03, P19.

### E2E-PARCEIROS-14 · NFR03-AC04

**Aprovado.** Seleção de distribuição e evidências de homologação inspecionada: nomes protegidos/logs, assinaturas usuais, números sintéticos e chave nas saídas.

Provas externas: P20, P12, P16.

## Verificação adicional · X09-MAIN

**Bloqueado.** Candidata integrada localmente; não está em main. Executar verificação formal após integrações remotas em main.

Provas externas: Sem anexo.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `sdd-v1-integrada.json` | `495191bb4722aee962785fd366dc99fb9f90b70d1f07c5804430c89477492ebb` |
| P02 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P03 | `completa-f01-f04/http-telas.json` | `80f1a068f873495e23b326be7ac1b6df48146b169b8c4af018fbf3ad2e7743fb` |
| P04 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P05 | `completa-f01-f04/vitrine-draft.png` | `a090bb4ae36f449864851682193f6408e2aa369cfa96a732f393361b16984870` |
| P06 | `completa-f01-f04/vitrine-2.png` | `abb3a451140d3ebf124adccacdbf4140ccb7888572c8eb7818d8ce27dc8ba342` |
| P07 | `completa-f01-f04/vitrine-0.png` | `8702adfbd21b863bbd91ad8d748ab72f047ad2647b405b7ef493d12f835eceff` |
| P08 | `completa-f01-f04/vitrine-cancelled.png` | `a090bb4ae36f449864851682193f6408e2aa369cfa96a732f393361b16984870` |
| P09 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P10 | `completa-f01-f04/five.json` | `5a8e83142dcd9c4fba6bd80a6d1d7810e3791b37746a557306a698d9b7640ea2` |
| P11 | `completa-f01-f04/burst.txt` | `4bc7ff660271a292d58113ae53a8b4367cb1e61ada2d62900cbe5135df7a1923` |
| P12 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P13 | `completa-f01-f04/integrada-18116-real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P14 | `completa-f01-f04/integrada-18116-storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P15 | `completa-f01-f04/integrada-18116-x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P16 | `completa-f01-f04/auditoria.json` | `f8353d58fb5b979c90d72f42d8415d78f63e00849097d36ce6a283edd3fbc1d1` |
| P17 | `completa-f01-f04/boot.json` | `42fcc4ec02c058fa289d1c55a6ff17c30d1cb56e7119d9b241e220e114bff09b` |
| P18 | `completa-f01-f04/cadastro.png` | `7a05bc480177f73d5cbb8d24c74d54bb866ac17567268f05f44ba00b6a779fbb` |
| P19 | `completa-f01-f04/compra-ui.json` | `fa9a57d43e254a08996cd4981ee109cd6c1ccd0ba48e55a15c3c357929ef8180` |
| P20 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
