# F05 — avaliação integrada complementada

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 14 aprovados entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A consolidação reúne as avaliações independentes da candidata, os ensaios complementares de F01/F04 e F02/F03 e a reavaliação de gestão de F05.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `ea6a4dff44656796ec1291e652e2d28a2f03ae28373833a792066b4db6de733e`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

Na primeira execução visual, o seletor para a mensagem de recusa de B expirou (P02). O ensaio corrigido confirmou HTTP 404, ausência de dados privados e o mesmo texto apresentado para um ID inexistente (P03).

A [avaliação integrada inicial](2026-12-17-616635a-integrada-inicial.md) conserva os resultados anteriores à complementação.

## Resultados por item

### E2E-GESTAO-01 · F05-AC01

**Aprovado.** Códigos inventado e estrangeiro, pendente, recusado e cancelado mostraram a precedência esperada. Duas sessões de A chegaram à barreira: uma entrada liberada, uma já utilizada e um único check-in.

Provas externas: P04, P05, P06, P07.

### E2E-GESTAO-02 · F05-AC02

**Aprovado.** Dois ingressos, cancelamento antes do retorno lento, exclusão de ambas as ofertas, recusa de edição e republicação, zero vagas e estados terminais aos 45 s.

Provas externas: P04, P05.

### E2E-GESTAO-03 · F05-AC03

**Aprovado.** O painel apresentou (3,0,0,0,35000,0), (3,0,1,0,35000,0) e (0,0,0,0,0,3).

Provas externas: P04.

### E2E-GESTAO-04 · F05-AC04

**Aprovado.** A, B, participante e visitante foram exercitados nos dois canais. Todas as mutações recusadas preservaram, por comparação integral, os eventos e histórico pessoal. Respostas omitiram nome, códigos e métricas.

Provas externas: P03, P08, P06, P07, P09.

### E2E-GESTAO-05 · F05-AC05

**Aprovado.** Em Chrome a 320 px, criação, edição e releitura, publicação, compra, check-in, cancelamento e nova abertura mantiveram a URL e os controles de estado. Seis indicadores e feedback de entrada no painel.

Provas externas: P04, P03, P05, P09, P10.

### E2E-GESTAO-06 · F05-SEC01

**Aprovado.** Quatro comandos em estados aplicáveis recusados para B; dono sem CSRF e com CSRF inválido recebeu 403. O snapshot completo dos dois eventos e do histórico dos ingressos foi idêntico após cada tentativa.

Provas externas: P08, P06, P07.

### E2E-GESTAO-07 · NFR02-AC01

**Aprovado.** Cada rajada independente de 30 para 5 vagas produziu cinco 202, 25 conflitos e cinco confirmados até dez segundos.

Provas externas: P04.

### E2E-GESTAO-08 · NFR02-AC02

**Aprovado.** Uma barreira sincronizou os dois canais: um 202 e um 409; as duas listagens tiveram zero vagas.

Provas externas: P04.

### E2E-GESTAO-09 · NFR02-AC03

**Aprovado.** Cinco respostas pendentes e destinos esperados; tempos observados pela API e pelo PostgreSQL: rápidos entre 3,048 e 3,277 s; lentos 35,126 e 35,139 s.

Provas externas: P04, P11.

### E2E-GESTAO-10 · NFR02-AC04

**Aprovado.** Em até dez segundos e após 45 s: refunded/cancelled, zero vagas e receita.

Provas externas: P04, P05.

### E2E-GESTAO-11 · NFR03-AC01

**Aprovado.** Seed, configuração distribuída, chave de parceiro e README conferidos contra três identidades fictícias e serviços isolados.

Provas externas: P11, P12, P13.

### E2E-GESTAO-12 · NFR03-AC02

**Aprovado.** Cadastro com nome, e-mail e senha, compras web e parceira e igualdade exata dos campos das respostas e da consulta.

Provas externas: P08, P04, P14, P15, P16.

### E2E-GESTAO-13 · NFR03-AC03

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético.

Provas externas: P11, P08, P15, P17.

### E2E-GESTAO-14 · NFR03-AC04

**Aprovado.** Seleção de distribuição e evidências de homologação inspecionada: nomes protegidos/logs, assinaturas usuais, números sintéticos e chave nas saídas.

Provas externas: P18, P11, P12.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `sdd-v1-integrada.json` | `495191bb4722aee962785fd366dc99fb9f90b70d1f07c5804430c89477492ebb` |
| P02 | `integracao-evaluate/ui-primeira.json` | `4027419a5c404a60bd622e67ffcd3d287157927733186bdcabf16f715b0dca70` |
| P03 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P04 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P05 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P06 | `completa-f05/http.json` | `b6f5aa14d9a16b75469731ab19b1de36ff9f763cc8bacfbfe1c0bffd8146a6c6` |
| P07 | `completa-f05/api.py` | `b504e1178e76d75b254b188ccbc6937025622abf692a1297137301e427196d68` |
| P08 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P09 | `completa-f05/ui.json` | `43a8c8363df656e4f840b038cd99e4b03ba31806639b4ed35012653264e4dcac` |
| P10 | `completa-f05/ui.cjs` | `ac80c5ec4928e5946a860f41a9fb424f3ccc2fd8a5ffd091c0831767ab84ca54` |
| P11 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P12 | `completa-f01-f04/auditoria.json` | `f8353d58fb5b979c90d72f42d8415d78f63e00849097d36ce6a283edd3fbc1d1` |
| P13 | `completa-f01-f04/boot.json` | `42fcc4ec02c058fa289d1c55a6ff17c30d1cb56e7119d9b241e220e114bff09b` |
| P14 | `completa-f01-f04/cadastro.png` | `7a05bc480177f73d5cbb8d24c74d54bb866ac17567268f05f44ba00b6a779fbb` |
| P15 | `completa-f01-f04/http-telas.json` | `80f1a068f873495e23b326be7ac1b6df48146b169b8c4af018fbf3ad2e7743fb` |
| P16 | `completa-f01-f04/five.json` | `5a8e83142dcd9c4fba6bd80a6d1d7810e3791b37746a557306a698d9b7640ea2` |
| P17 | `completa-f01-f04/compra-ui.json` | `fa9a57d43e254a08996cd4981ee109cd6c1ccd0ba48e55a15c3c357929ef8180` |
| P18 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
