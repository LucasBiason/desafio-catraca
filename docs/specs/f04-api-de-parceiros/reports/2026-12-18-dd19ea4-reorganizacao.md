# F04 — avaliação da reorganização dos serviços

**Data da execução** 18/12/2026 · **Revisão Git** `dd19ea403cdae61dd55822fd68085d0d57879a73`

**Resultado** 14 de 14 itens P0D aprovados. A verificação suplementar X09 em main permanece bloqueada. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. Os ensaios utilizaram um clone limpo da revisão intermediária, a entrada `./project` da raiz, o Compose de `infra/` e um PostgreSQL exclusivo.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `0901b07d64853b271f81521cc8c229ded67059d1396d38ce267da1d4580bfe71`. O validador `evaluation_manifest.py` verificou o manifesto P01 e as provas vinculadas. A validação P02 registra o estado geral `pending`.

## Resultados por item

### API-PARCEIROS-01 · F04-AC01

**Aprovado.** Oito operações em três rotas sem credencial válida responderam 401 sem nova venda.

Provas externas: P03.

### API-PARCEIROS-02 · F04-AC02

**Aprovado.** Oferta passou de ausente para publicada com vagas 2/1/0 e desapareceu após cancelar; preços e horários coincidiam nos dois catálogos.

Provas externas: P03.

### API-PARCEIROS-03 · F04-AC03

**Aprovado.** Validação 422, evento indisponível 404, esgotamento 409 e 202 com exatamente três campos.

Provas externas: P03.

### API-PARCEIROS-04 · F04-AC04

**Aprovado.** Consulta dos dois canais para pending/confirmed/declined/cancelled/refunded; cinco campos e tipos exatos, entrada preservada após estorno, desconhecido 404.

Provas externas: P03, P04.

### E2E-PARCEIROS-05 · F04-AC05

**Aprovado.** Duas rajadas de trinta: 5 aceites, 25 sold_out, 5 confirmados e zero vagas por evento em 4,16 s e 3,71 s.

Provas externas: P05.

### E2E-PARCEIROS-06 · F04-SEC01

**Aprovado.** Respostas e diagnósticos tiveram zero ocorrências dos identificadores sensíveis de teste.

Provas externas: P03, P06.

### E2E-PARCEIROS-07 · NFR02-AC01

**Aprovado.** Duas rodadas de 30 para cinco vagas, ambas com cinco confirmados antes de dez segundos.

Provas externas: P05.

### E2E-PARCEIROS-08 · NFR02-AC02

**Aprovado.** Barreira web/parceiro para uma vaga: 202 e 409, zero vagas nas duas listagens, código do vencedor conferido.

Provas externas: P07.

### E2E-PARCEIROS-09 · NFR02-AC03

**Aprovado.** Cinco pagamentos pendentes: rápidos em 3,24–3,41 s e lentos em 35,27–35,34 s; estados finais previstos observados pelo HTTP.

Provas externas: P06.

### E2E-PARCEIROS-10 · NFR02-AC04

**Aprovado.** Rápida confirmada e lenta pendente canceladas. A primeira estornou e a segunda permaneceu cancelada, com reconfirmação aos 45 s.

Provas externas: P04, P06.

### E2E-PARCEIROS-11 · NFR03-AC01

**Aprovado.** Seed de três identidades sintéticas e chave de demonstração documentada; bootstrap em banco vazio.

Provas externas: P08, P09.

### E2E-PARCEIROS-12 · NFR03-AC02

**Aprovado.** Cadastro com somente email/name/password; compra aceita com três campos exatos e projeção com cinco em ambos os canais.

Provas externas: P10, P03, P04.

### E2E-PARCEIROS-13 · NFR03-AC03

**Aprovado.** Zero marcadores integrais no HTML e DOM, respostas de sucesso/erro, histórico pessoal, dump incluindo fila e diagnósticos.

Provas externas: P03, P11, P06.

### E2E-PARCEIROS-14 · NFR03-AC04

**Aprovado.** Inventário versionado e amostra de 13 resultados sanitizados examinados, zero ocorrências de caminhos sensíveis e marcadores na seleção.

Provas externas: P08.

### X09-MAIN · verificação suplementar

**Bloqueado.** Execução local na revisão intermediária.

**Condição de retomada.** Repetir a composição pós-merge no SHA remoto de main.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. Os hashes correspondem aos arquivos originais.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `org-f01-f04/evaluation.json` | `3a7959a1afb8fbc5865e17ead426fd73ec66f8f9193eef82e5773a31c14dc385` |
| P02 | `org-f01-f04/validacao.json` | `07400b31baa08cfb96e4a7ffab0213d8263f5b338e2efbb652dcbbc93724dd12` |
| P03 | `org-f01-f04/http.json` | `68d4af1bb4b928a9922b6fda79e552ad76494aac29b93bde2f3bfee30f7a1d91` |
| P04 | `org-f01-f04/five.json` | `8f5e5c7ff8841c8f68f459d7798185e622c24eb89d1a6f636a79e0df1501c563` |
| P05 | `org-f01-f04/burst.txt` | `02f4feffd76a11af65bfffe0aa108e60ee6706971f08552c8c340a75ad391f31` |
| P06 | `org-f01-f04/estados.txt` | `fd5344accf21b277095791ad8885373a2368e58a496b6adcb994e6fd4a3ae5e3` |
| P07 | `org-f01-f04/extras.txt` | `720af751137aca88493a9848055f9a825da22649187b45b6b046754521bafbe4` |
| P08 | `org-f01-f04/audit.json` | `9244df026347de8ccf718d735c0d8f7db9c7d0b159f3163ab894a8ce4bfbacc4` |
| P09 | `org-f01-f04/boot.json` | `a746dd79fda4d6fc0c6e7cb4872159abaf361f1c0d5dba2c8cc9d89ec9762760` |
| P10 | `org-f01-f04/campos.json` | `791e37e9ec44921c7c680154278c77a0ee8e75131bfc7cbe55fd7147985850f1` |
| P11 | `org-f01-f04/compra-ui.json` | `64a34c80d04ed759cfb71003f1e334a58ca5be95c34bd55ce36b82719cfef523` |
