# F01 — avaliação integrada inicial

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 3 aprovados · 1 bloqueado · 10 sem execução integral entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A matriz registra a execução independente desta revisão.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `1a9bc1b1d2da0e77114f07379e28920f155a1ee8d5c6f3b47dbffe82d14bf9b7`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

## Resultados por item

### E2E-F01-01 · F01-AC01

**Não executado integralmente.** Login de A/B/P e acesso foram observados.

**Condição de retomada.** Registrar as identidades nominais e papéis nas três contas do navegador em primeira subida.

Provas externas: P02, P03.

### E2E-F01-02 · F01-AC02

**Aprovado.** 42 testes backend e 5 frontend; build, porta livre, zero containers, IDs da seed persistentes.

Provas externas: P04, P05, P06, P07.

### E2E-F01-03 · F01-AC03

**Não executado integralmente.** Conta nova autenticou e acessou o histórico.

**Condição de retomada.** Verificar logout e reapresentação do cookie revogado no navegador e API.

Provas externas: P03, P05.

### E2E-F01-04 · F01-SEC01

**Não executado integralmente.** Participante não conseguiu executar operações de gestão.

**Condição de retomada.** Verificar solicitação de cadastro com campo de papel extra e ausência de criação privilegiada.

Provas externas: P03.

### E2E-F01-05 · F01-SEC02

**Não executado integralmente.** Visitante sem sessão recebeu recusa.

**Condição de retomada.** Conferir senha incorreta, cookie inválido e revogado e contagens de exposição nos destinos previstos.

Provas externas: P03.

### E2E-F01-06 · NFR01-AC01

**Não executado integralmente.** Instância isolada subiu e reiniciou.

**Condição de retomada.** Capturar a cronologia de banco/bootstrap/backend e toda a publicação de portas na primeira subida.

Provas externas: P05.

### E2E-F01-07 · NFR01-AC02

**Aprovado.** Três identidades únicas conservaram a assinatura de IDs. Cadastro novo voltou a entrar após down/up.

Provas externas: P05, P06, P07.

### E2E-F01-08 · NFR01-AC03

**Aprovado.** A porta do frontend recusou a conexão e zero containers do projeto estavam ativos.

Provas externas: P05.

### E2E-F01-09 · NFR01-AC04

**Bloqueado.** Na candidata local, gates terminaram com 42 + 5 testes e build verdes.

**Condição de retomada.** Repetir em clone do SHA integrado à main remota quando existir.

Provas externas: P04.

### E2E-F01-10 · NFR01-AC05

**Não executado integralmente.** Compra web aceita e perfil 0001 confirmado nos tempos esperados.

**Condição de retomada.** Registrar recuperação de Meus ingressos no navegador antes e depois da confirmação nessa compra.

Provas externas: P08, P06.

### E2E-F01-11 · NFR03-AC01

**Não executado integralmente.** Contagem da seed no banco identificou três contas.

**Condição de retomada.** Inspecionar toda a configuração distribuída, amostras e fixtures na revisão, relacionando as origens de cada credencial.

Provas externas: P06.

### E2E-F01-12 · NFR03-AC02

**Não executado integralmente.** Cadastro e compras nos dois canais tiveram sucesso.

**Condição de retomada.** Capturar campos visíveis do cadastro e validar igualdade exata das chaves das respostas, inclusive consulta.

Provas externas: P03, P08.

### E2E-F01-13 · NFR03-AC03

**Não executado integralmente.** Nenhum dos cinco números sintéticos apareceu no dump com filas ou logs; campos inválidos testados.

**Condição de retomada.** Pesquisar os marcadores em HTML, JSON e histórico também, incluindo entrada JSON truncada.

Provas externas: P06, P03.

### E2E-F01-14 · NFR03-AC04

**Não executado integralmente.** As evidências agregadas apresentam dados sintéticos e contagens.

**Condição de retomada.** Auditar separadamente toda a seleção de arquivos de distribuição e evidência da candidata contra o contrato.

Provas externas: P09, P06.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `integracao-evaluate/sdd-v1.json` | `c7df3e2fd7654ea4a6956cf617fc3cb435bd436c758b9c9fd20a765695823369` |
| P02 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P03 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P04 | `integracao-evaluate/gates.txt` | `f0791bae487767f0b412e9e5135376ebe77503ea45ad1e853c0c37cec4d8a5c8` |
| P05 | `integracao-evaluate/persist.txt` | `5c49ff247e9ee01a2b9f7df307a68862b0c9313bde3840a984fd429327b4fe4c` |
| P06 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P07 | `integracao-evaluate/storage-pos-reinicio.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P08 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P09 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
