# F04 — avaliação integrada inicial

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 4 aprovados · 10 sem execução integral entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A matriz registra a execução independente desta revisão.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `0901b07d64853b271f81521cc8c229ded67059d1396d38ce267da1d4580bfe71`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

## Resultados por item

### API-PARCEIROS-01 · F04-AC01

**Não executado integralmente.** As três operações recusaram ausência de chave.

**Condição de retomada.** Repetir com chave incorreta, IDs inválidos e JSON truncado, comprovando precedência.

Provas externas: P02.

### API-PARCEIROS-02 · F04-AC02

**Não executado integralmente.** Catálogos concordaram em disponibilidade, ID, horário e preço.

**Condição de retomada.** Registrar ambos durante rascunho, publicação, esgotamento e cancelamento do mesmo evento de duas vagas.

Provas externas: P02, P03.

### API-PARCEIROS-03 · F04-AC03

**Não executado integralmente.** Compra pendente, 422 inválido, 404 indisponível e conflitos observados.

**Condição de retomada.** Executar matriz JSON truncado/inválido versus estados do evento, comparar exatamente os corpos.

Provas externas: P02, P03.

### API-PARCEIROS-04 · F04-AC04

**Não executado integralmente.** Ingresso consultado após check-in e após estorno/cancelamento.

**Condição de retomada.** Registrar todos os campos para os cinco estados e ID ausente nos dois canais.

Provas externas: P03, P04.

### E2E-PARCEIROS-05 · F04-AC05

**Não executado integralmente.** Duas rajadas 5/25, total confirmado e vagas corretos.

**Condição de retomada.** Comparar também o corpo sold_out em cada um dos 25 conflitos.

Provas externas: P03.

### E2E-PARCEIROS-06 · F04-SEC01

**Não executado integralmente.** Cartões sintéticos não apareceram nos diagnósticos.

**Condição de retomada.** Pesquisar também a chave de teste, respostas HTTP e erros em todos os destinos.

Provas externas: P05.

### E2E-PARCEIROS-07 · NFR02-AC01

**Aprovado.** Cada rajada independente de 30 para 5 vagas produziu cinco 202, 25 conflitos e cinco confirmados até dez segundos.

Provas externas: P03.

### E2E-PARCEIROS-08 · NFR02-AC02

**Aprovado.** Uma barreira sincronizou os dois canais: um 202 e um 409; as duas listagens tiveram zero vagas.

Provas externas: P03.

### E2E-PARCEIROS-09 · NFR02-AC03

**Aprovado.** Cinco respostas pendentes e destinos esperados; tempos observados pela API e pelo PostgreSQL: rápidos entre 3,048 e 3,277 s; lentos 35,126 e 35,139 s.

Provas externas: P03, P05.

### E2E-PARCEIROS-10 · NFR02-AC04

**Aprovado.** Em até dez segundos e após 45 s: refunded/cancelled, zero vagas e receita.

Provas externas: P03, P04.

### E2E-PARCEIROS-11 · NFR03-AC01

**Não executado integralmente.** Contagem da seed no banco identificou três contas.

**Condição de retomada.** Inspecionar toda a configuração distribuída, amostras e fixtures na revisão, relacionando as origens de cada credencial.

Provas externas: P05.

### E2E-PARCEIROS-12 · NFR03-AC02

**Não executado integralmente.** Cadastro e compras nos dois canais tiveram sucesso.

**Condição de retomada.** Capturar campos visíveis do cadastro e validar igualdade exata das chaves das respostas, inclusive consulta.

Provas externas: P02, P03.

### E2E-PARCEIROS-13 · NFR03-AC03

**Não executado integralmente.** Nenhum dos cinco números sintéticos apareceu no dump com filas ou logs; campos inválidos testados.

**Condição de retomada.** Pesquisar os marcadores em HTML, JSON e histórico também, incluindo entrada JSON truncada.

Provas externas: P05, P02.

### E2E-PARCEIROS-14 · NFR03-AC04

**Não executado integralmente.** As evidências agregadas apresentam dados sintéticos e contagens.

**Condição de retomada.** Auditar separadamente toda a seleção de arquivos de distribuição e evidência da candidata contra o contrato.

Provas externas: P06, P05.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `integracao-evaluate/sdd-v1.json` | `c7df3e2fd7654ea4a6956cf617fc3cb435bd436c758b9c9fd20a765695823369` |
| P02 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P03 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P04 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P05 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P06 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
