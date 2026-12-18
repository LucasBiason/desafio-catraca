# F05 — avaliação integrada inicial

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 6 aprovados · 8 sem execução integral entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A matriz registra a execução independente desta revisão.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `ea6a4dff44656796ec1291e652e2d28a2f03ae28373833a792066b4db6de733e`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

Na primeira execução visual, o seletor para a mensagem de recusa de B expirou (P02). O ensaio corrigido confirmou HTTP 404, ausência de dados privados e o mesmo texto apresentado para um ID inexistente (P03).

## Resultados por item

### E2E-GESTAO-01 · F05-AC01

**Não executado integralmente.** As cinco mensagens e a entrada repetida foram observadas.

**Condição de retomada.** Executar e documentar as duas leituras simultâneas do mesmo código e o código de outro evento.

Provas externas: P04, P05.

### E2E-GESTAO-02 · F05-AC02

**Aprovado.** Dois ingressos, cancelamento antes do retorno lento, exclusão de ambas as ofertas, recusa de edição e republicação, zero vagas e estados terminais aos 45 s.

Provas externas: P04, P05.

### E2E-GESTAO-03 · F05-AC03

**Aprovado.** O painel apresentou (3,0,0,0,35000,0), (3,0,1,0,35000,0) e (0,0,0,0,0,3).

Provas externas: P04.

### E2E-GESTAO-04 · F05-AC04

**Não executado integralmente.** A/B/P/visitante tiveram acessos e recusas esperados; todos os quatro comandos foram negados.

**Condição de retomada.** Comparar o estado privado completo antes e depois das quatro mutações recusadas.

Provas externas: P03, P06.

### E2E-GESTAO-05 · F05-AC05

**Não executado integralmente.** A URL sobreviveu a publicação, check-in, cancelamento e recarga.

**Condição de retomada.** Registrar edição pelo mesmo formulário e controles aplicáveis em cada estado.

Provas externas: P04, P03, P05.

### E2E-GESTAO-06 · F05-SEC01

**Não executado integralmente.** As quatro ações exigiram papel, titularidade e CSRF.

**Condição de retomada.** Confrontar snapshot completo do dono antes/depois e tentar cada ação em seu próprio estado aplicável.

Provas externas: P06.

### E2E-GESTAO-07 · NFR02-AC01

**Aprovado.** Cada rajada independente de 30 para 5 vagas produziu cinco 202, 25 conflitos e cinco confirmados até dez segundos.

Provas externas: P04.

### E2E-GESTAO-08 · NFR02-AC02

**Aprovado.** Uma barreira sincronizou os dois canais: um 202 e um 409; as duas listagens tiveram zero vagas.

Provas externas: P04.

### E2E-GESTAO-09 · NFR02-AC03

**Aprovado.** Cinco respostas pendentes e destinos esperados; tempos observados pela API e pelo PostgreSQL: rápidos entre 3,048 e 3,277 s; lentos 35,126 e 35,139 s.

Provas externas: P04, P07.

### E2E-GESTAO-10 · NFR02-AC04

**Aprovado.** Em até dez segundos e após 45 s: refunded/cancelled, zero vagas e receita.

Provas externas: P04, P05.

### E2E-GESTAO-11 · NFR03-AC01

**Não executado integralmente.** Contagem da seed no banco identificou três contas.

**Condição de retomada.** Inspecionar toda a configuração distribuída, amostras e fixtures na revisão, relacionando as origens de cada credencial.

Provas externas: P07.

### E2E-GESTAO-12 · NFR03-AC02

**Não executado integralmente.** Cadastro e compras nos dois canais tiveram sucesso.

**Condição de retomada.** Capturar campos visíveis do cadastro e validar igualdade exata das chaves das respostas, inclusive consulta.

Provas externas: P06, P04.

### E2E-GESTAO-13 · NFR03-AC03

**Não executado integralmente.** Nenhum dos cinco números sintéticos apareceu no dump com filas ou logs; campos inválidos testados.

**Condição de retomada.** Pesquisar os marcadores em HTML, JSON e histórico também, incluindo entrada JSON truncada.

Provas externas: P07, P06.

### E2E-GESTAO-14 · NFR03-AC04

**Não executado integralmente.** As evidências agregadas apresentam dados sintéticos e contagens.

**Condição de retomada.** Auditar separadamente toda a seleção de arquivos de distribuição e evidência da candidata contra o contrato.

Provas externas: P08, P07.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `integracao-evaluate/sdd-v1.json` | `c7df3e2fd7654ea4a6956cf617fc3cb435bd436c758b9c9fd20a765695823369` |
| P02 | `integracao-evaluate/ui-primeira.json` | `4027419a5c404a60bd622e67ffcd3d287157927733186bdcabf16f715b0dca70` |
| P03 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P04 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P05 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P06 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P07 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P08 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
