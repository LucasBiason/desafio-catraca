# F03 — avaliação integrada complementada

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 17 aprovados · 1 bloqueado entre 18 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A consolidação reúne as avaliações independentes da candidata, os ensaios complementares de F01/F04 e F02/F03 e a reavaliação de gestão de F05.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `bfdd2fcf1d86b8983b57bb6d64a68bedab35fdb626fb5a8275f3b3d33c378f84`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

A [avaliação integrada inicial](2026-12-17-616635a-integrada-inicial.md) conserva os resultados anteriores à complementação.

## Resultados por item

### E2E-RESERVA-01 · F03-AC01

**Aprovado.** Venda do rascunho recusada, zero ingressos. Após publicar, uma reserva lenta ocupou uma de duas vagas. Reload do histórico em 2,01 s mostrou um ingresso pendente.

Provas externas: P02, P03, P04, P05.

### E2E-PRECO-01 · F03-AC02

**Aprovado.** Duas compras confirmadas a 10000 e uma a 15000, nos canais pessoal e parceiro. Impossível reduzir abaixo da ocupação; rollback integral e receita 35000 na gestão.

Provas externas: P02, P06, P07, P08.

### E2E-DISPUTA-01 · F03-AC03

**Aprovado.** Duas sessões web disputaram a última vaga. Mais duas disputas com barreira e separação de 18 ms entre envios fizeram cada canal vencer uma vez. Cada caso persistiu um ingresso, exibiu zero vagas nos dois catálogos, e ID/código do recibo coincidiram com a consulta. A interface exibiu Ingressos esgotados.

Provas externas: P02, P09, P07, P08, P10, P11.

### E2E-GATEWAY-01 · F03-AC04

**Aprovado.** Cartões curto, longo e alfanumérico receberam 422, sem ocupar vagas. Cinco perfis iniciaram pending e terminaram na ordem esperada; exatamente duas confirmações ocuparam vagas.

Provas externas: P02, P12, P09, P13.

### UI-HISTORICO-01 · F03-AC05

**Aprovado.** Duas novas contas compraram pela SPA e acompanharam ingressos distintos do estado pendente ao confirmado, sem cruzar históricos. Após logout a página redirecionou ambas para login.

Provas externas: P12, P14, P15, P16.

### E2E-ESTORNO-01 · F03-AC06

**Aprovado.** Cancelamento repetido na gestão com aprovado rápido e pendente lento conservou estados refunded/cancelled, disponibilidade zero e seis indicadores. Leituras imediata e aos 45 s.

Provas externas: P02, P06, P07, P08.

### E2E-PRIVACIDADE-01 · F03-SEC01

**Aprovado.** O mesmo e-mail comprou nos canais pessoal e parceiro. Com seletor de terceiro o histórico da sessão continha somente a compra pessoal, e o ticket parceiro tinha participant_id nulo no PostgreSQL.

Provas externas: P12, P08, P09.

### E2E-CARTAO-01 · F03-SEC02

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético. A avaliação F03 também verificou marcadores em resposta malformada, histórico, tabelas e logs.

Provas externas: P17, P18, P19, P20, P21.

### E2E-RAJADAS-01 · NFR02-AC01

**Bloqueado.** X05/X09 na candidata local: duas rajadas 5/25 e cinco confirmados por evento até dez segundos.

**Condição de retomada.** Repetir a etapa explicitamente pós-merge na revisão integrada remota.

Provas externas: P02.

### E2E-CANAIS-01 · NFR02-AC02

**Aprovado.** Nas duas ordens, barreira web/parceiro, uma venda 202 e uma 409, uma linha pela consulta SQL, zero vagas nas duas listagens e correspondência exata do ID e código do vencedor consultado pelo contrato.

Provas externas: P02, P07, P08.

### E2E-TEMPOS-01 · NFR02-AC03

**Aprovado.** Cinco compras com Agente ativo, observadas em consultas periódicas ao histórico. Instantes UTC de criação e transição do ticket foram confirmados no PostgreSQL nos cinco grupos.

Provas externas: P02, P17, P13, P09.

### E2E-RETORNO-01 · NFR02-AC04

**Aprovado.** Consulta do estornado e do cancelado logo após cancelamento e aos 45 s. Após o vencimento, duas entregas HTTP autenticadas do mesmo job lento retornaram 204; não mudaram os estados nem vagas/receita zero.

Provas externas: P02, P06, P07, P08.

### E2E-FIXTURES-01 · NFR03-AC01

**Aprovado.** Seed, configuração distribuída, chave de parceiro e README conferidos contra três identidades fictícias e serviços isolados.

Provas externas: P17, P22, P23.

### E2E-CAMPOS-01 · NFR03-AC02

**Aprovado.** Cadastro com nome, e-mail e senha, compras web e parceira e igualdade exata dos campos das respostas e da consulta.

Provas externas: P12, P02, P24, P18, P25.

### E2E-REDACAO-01 · NFR03-AC03

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético. A avaliação F03 também verificou marcadores em resposta malformada, histórico, tabelas e logs.

Provas externas: P17, P12, P18, P19, P20, P21.

### E2E-EVIDENCIA-01 · NFR03-AC04

**Aprovado.** Seleção de distribuição e evidências de homologação inspecionada: nomes protegidos/logs, assinaturas usuais, números sintéticos e chave nas saídas.

Provas externas: P26, P17, P22.

### E2E-OPERACAO-01 · F03-AC02

**Aprovado.** Dois ingressos pela API parceira, entrada do rápido pela gestão, checkedIn true somente no rápido. Seis métricas, statuses e indicadores checkedIn comparados antes, em até 10 s e aos 45 s após cancelar; dois catálogos e venda recusada conferidos.

Provas externas: P02, P06, P07, P08.

### E2E-OPERACAO-01 · F03-AC06

**Aprovado.** Dois ingressos pela API parceira, entrada do rápido pela gestão, checkedIn true somente no rápido. Seis métricas, statuses e indicadores checkedIn comparados antes, em até 10 s e aos 45 s após cancelar; dois catálogos e venda recusada conferidos.

Provas externas: P02, P06, P07, P08.

### E2E-COMMIT-01 · F03-AC01

**Aprovado.** Erro real do banco antes do commit não deixou ingresso/job órfãos. Retry criou um de cada. Outra reserva ficou pending/waiting com agente parado e aplicou ao reiniciar. Repetições privadas 204/204 e conflito 409, agente sem porta publicada e contrato fora do proxy.

Provas externas: P02, P27, P28.

### E2E-COMMIT-01 · F03-AC04

**Aprovado.** Erro real do banco antes do commit não deixou ingresso/job órfãos. Retry criou um de cada. Outra reserva ficou pending/waiting com agente parado e aplicou ao reiniciar. Repetições privadas 204/204 e conflito 409, agente sem porta publicada e contrato fora do proxy.

Provas externas: P02, P12, P27, P28.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `sdd-v1-integrada.json` | `495191bb4722aee962785fd366dc99fb9f90b70d1f07c5804430c89477492ebb` |
| P02 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P03 | `completa-f02-f03/reserve.json` | `2a0bdc86ab914c502cfbc86f30f4fe59e0e2452504a8d7870c3c52bc52b15f86` |
| P04 | `completa-f02-f03/reserve-http.json` | `014df82398ff142022ed919ebf3604a4018bc8162634a4035233926a9fe028ac` |
| P05 | `completa-f02-f03/pending-on-reload.png` | `7156ba43e7cbe12a36df6b16aa63a03809d747956fb24f60827a391baef24f36` |
| P06 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P07 | `completa-f02-f03/composition.json` | `0e637f453bf7025f0d99ba52ef4856a5be8f3851fa27417be1be0c9edade1f9a` |
| P08 | `completa-f02-f03/composed-http.json` | `b6a87ea4318396b189aa5eb0c5fd7274150bb6e10bfd0a4eed3a700897a07383` |
| P09 | `completa-f02-f03/http.json` | `c2d02d06b5e2a879f568decc44631e350e0deb3fd01e9e478226fc7131923bbc` |
| P10 | `completa-f02-f03/links.json` | `54f7ee15d099b98ae7f8d716a06f63b4818df3f463ca09c4998b0cafe67b1457` |
| P11 | `completa-f02-f03/sold-out.png` | `5ecd591ad3187bd4f9603093571e4b0ed9729cb8fd6e60c478c1aafa3dbfe850` |
| P12 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P13 | `completa-f02-f03/time-windows.json` | `da1c12f20c0adbbe6b2e59b4d32f2ee05f82f04abe6ab96710b6a1a6015f551d` |
| P14 | `completa-f02-f03/x02.json` | `15609888ce78ff7fba3517b65b3797de398388a567799ce7d30782770f3ce3ac` |
| P15 | `completa-f02-f03/x02-0.png` | `07519f2c2c3641b2a98b5776c2434a7ca3c78df9d0dbb74a6f9e2a4cea21eda9` |
| P16 | `completa-f02-f03/x02-1.png` | `43cfcd572d5cb7bba3f2999f49587c8b66263056d7dbcf7ac9a93afc6b0c5af6` |
| P17 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P18 | `completa-f01-f04/http-telas.json` | `80f1a068f873495e23b326be7ac1b6df48146b169b8c4af018fbf3ad2e7743fb` |
| P19 | `completa-f01-f04/compra-ui.json` | `fa9a57d43e254a08996cd4981ee109cd6c1ccd0ba48e55a15c3c357929ef8180` |
| P20 | `completa-f02-f03/malformed.json` | `93c5aae89e0e0d387c97fc594ac17f7ccf4e5b63011d7cff8f5e06a36f306982` |
| P21 | `completa-f02-f03/redaction.json` | `879952d71e304bf7bc5588e24024c3c85cfb6dbaa79063f421c9eccb90634844` |
| P22 | `completa-f01-f04/auditoria.json` | `f8353d58fb5b979c90d72f42d8415d78f63e00849097d36ce6a283edd3fbc1d1` |
| P23 | `completa-f01-f04/boot.json` | `42fcc4ec02c058fa289d1c55a6ff17c30d1cb56e7119d9b241e220e114bff09b` |
| P24 | `completa-f01-f04/cadastro.png` | `7a05bc480177f73d5cbb8d24c74d54bb866ac17567268f05f44ba00b6a779fbb` |
| P25 | `completa-f01-f04/five.json` | `5a8e83142dcd9c4fba6bd80a6d1d7810e3791b37746a557306a698d9b7640ea2` |
| P26 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
| P27 | `completa-f02-f03/rollback.json` | `ffb92057cee647afdad66736bea4d28f63c9cfb647e6e89e1d6639eae57e5510` |
| P28 | `completa-f02-f03/durable.json` | `6c919e72a62d61d83d6ff282c805d27790dedb0d154e583dbe2785671f55f830` |
