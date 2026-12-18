# F02 — avaliação integrada inicial

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 11 sem execução integral entre 11 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A matriz registra a execução independente desta revisão.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `1017c9fd9ede04d195c2b3bd2f2690fcb119c874e44e052390d63ba6673425c1`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

Na primeira execução visual, o seletor para a mensagem de recusa de B expirou (P02). O ensaio corrigido confirmou HTTP 404, ausência de dados privados e o mesmo texto apresentado para um ID inexistente (P03).

## Resultados por item

### E2E-F02-01 · F02-AC01

**Não executado integralmente.** Seis variações inválidas em criação e edição foram recusadas.

**Condição de retomada.** Repetir removendo individualmente cada campo e comparar snapshot completo com o anterior.

Provas externas: P04.

### E2E-F02-02 · F02-AC02

**Não executado integralmente.** Casos de rascunho, publicação, mudança de preço e cancelamento exercitados.

**Condição de retomada.** Reproduzir a sequência e capacidade inicial exatas do item nos dois catálogos e registrar campos e códigos de erro.

Provas externas: P05, P04.

### E2E-F02-03 · F02-AC03

**Não executado integralmente.** Identidade da URL conservada após publicar/cancelar e venda recusada.

**Condição de retomada.** Registrar dois links em estados diferentes e a sequência após relogin ou, para X07, confirmar também o corpo exato do 404.

Provas externas: P03, P05, P06.

### E2E-F02-04 · F02-SEC01

**Não executado integralmente.** B teve 404, lista privada sem evento e mesma mensagem de ID ausente.

**Condição de retomada.** Capturar a vitrine sob sessão de B e o snapshot íntegro de A antes e depois das tentativas de B.

Provas externas: P04, P03.

### E2E-F02-05 · NFR03-AC01

**Não executado integralmente.** Contagem da seed no banco identificou três contas.

**Condição de retomada.** Inspecionar toda a configuração distribuída, amostras e fixtures na revisão, relacionando as origens de cada credencial.

Provas externas: P07.

### E2E-F02-06 · NFR03-AC02

**Não executado integralmente.** Cadastro e compras nos dois canais tiveram sucesso.

**Condição de retomada.** Capturar campos visíveis do cadastro e validar igualdade exata das chaves das respostas, inclusive consulta.

Provas externas: P04, P05.

### E2E-F02-07 · NFR03-AC03

**Não executado integralmente.** Nenhum dos cinco números sintéticos apareceu no dump com filas ou logs; campos inválidos testados.

**Condição de retomada.** Pesquisar os marcadores em HTML, JSON e histórico também, incluindo entrada JSON truncada.

Provas externas: P07, P04.

### E2E-F02-08 · NFR03-AC04

**Não executado integralmente.** As evidências agregadas apresentam dados sintéticos e contagens.

**Condição de retomada.** Auditar separadamente toda a seleção de arquivos de distribuição e evidência da candidata contra o contrato.

Provas externas: P08, P07.

### E2E-F02-09 · F02-AC02

**Não executado integralmente.** Casos de rascunho, publicação, mudança de preço e cancelamento exercitados.

**Condição de retomada.** Reproduzir a sequência e capacidade inicial exatas do item nos dois catálogos e registrar campos e códigos de erro.

Provas externas: P05, P04.

### E2E-F02-10 · F02-AC02

**Não executado integralmente.** Casos de rascunho, publicação, mudança de preço e cancelamento exercitados.

**Condição de retomada.** Reproduzir a sequência e capacidade inicial exatas do item nos dois catálogos e registrar campos e códigos de erro.

Provas externas: P05, P04.

### E2E-F02-11 · F02-AC03

**Não executado integralmente.** Identidade da URL conservada após publicar/cancelar e venda recusada.

**Condição de retomada.** Registrar dois links em estados diferentes e a sequência após relogin ou, para X07, confirmar também o corpo exato do 404.

Provas externas: P03, P05, P06.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `integracao-evaluate/sdd-v1.json` | `c7df3e2fd7654ea4a6956cf617fc3cb435bd436c758b9c9fd20a765695823369` |
| P02 | `integracao-evaluate/ui-primeira.json` | `4027419a5c404a60bd622e67ffcd3d287157927733186bdcabf16f715b0dca70` |
| P03 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P04 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P05 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P06 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P07 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P08 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
