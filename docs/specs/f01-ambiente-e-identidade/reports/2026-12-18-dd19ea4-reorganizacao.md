# F01 — avaliação da reorganização dos serviços

**Data da execução** 18/12/2026 · **Revisão Git** `dd19ea403cdae61dd55822fd68085d0d57879a73`

**Resultado** 13 de 14 itens P0D aprovados. O gate da F01 na revisão integrada em main permanece bloqueado. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. Os ensaios utilizaram um clone limpo da revisão intermediária, a entrada `./project` da raiz, o Compose de `infra/` e um PostgreSQL exclusivo.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `108512b33ed1fe11f6b0aca272e673eb2e5a8f1aeaa2f458b6fdf0326853fe23`. O validador `evaluation_manifest.py` verificou o manifesto P01 e as provas vinculadas. A validação P02 registra o estado geral `pending`.

## Resultados por item

### E2E-F01-01 · F01-AC01

**Aprovado.** Clone detached limpo, volume novo e três sessões de Chrome independentes para A, B e P; proxy e vitrine responderam.

Provas externas: P03, P04, P05.

### E2E-F01-02 · F01-AC02

**Aprovado.** 42 testes de backend, 5 de frontend, build e 3 testes do agente passaram. Após parada, porta livre e IDs persistentes.

Provas externas: P06, P03, P07.

### E2E-F01-03 · F01-AC03

**Aprovado.** Cadastro de participante pela SPA, logout 204 e consulta com sessão revogada 401; conta/gestão exigiram login.

Provas externas: P04, P05.

### E2E-F01-04 · F01-SEC01

**Aprovado.** Papel extra recusado 422; o mesmo e-mail pôde ser criado em seguida sem privilégio, e a gestão retornou 403.

Provas externas: P05.

### E2E-F01-05 · F01-SEC02

**Aprovado.** Senha incorreta, cookies inválido e revogado produziram 401 e zero ocorrências nos erros e diagnósticos.

Provas externas: P04.

### E2E-F01-06 · NFR01-AC01

**Aprovado.** Banco saudável antes do bootstrap; bootstrap encerrou antes do início do backend. Apenas o frontend publicou porta.

Provas externas: P03, P08.

### E2E-F01-07 · NFR01-AC02

**Aprovado.** As três linhas da seed conservaram IDs únicos e a pessoa cadastrada autenticou após down/up.

Provas externas: P07.

### E2E-F01-08 · NFR01-AC03

**Aprovado.** Única porta publicada recusou conexão após down e nenhum container do projeto permaneceu ativo.

Provas externas: P03, P07.

### E2E-F01-09 · NFR01-AC04

**Bloqueado.** Na revisão candidata local os três serviços passaram nos gates. A execução exigida em main permanece pendente.

**Condição de retomada.** Repetir gates na revisão integrada em main quando existir.

Provas externas: P06.

### E2E-F01-10 · NFR01-AC05

**Aprovado.** Compra real na vitrine, aceita com 202 e recarga em Meus ingressos mostrando pendente e depois confirmado em 3,282 s.

Provas externas: P09.

### E2E-F01-11 · NFR03-AC01

**Aprovado.** Seed de três identidades sintéticas e chave de demonstração documentada; bootstrap em banco vazio.

Provas externas: P08, P03.

### E2E-F01-12 · NFR03-AC02

**Aprovado.** Cadastro com somente email/name/password; compra aceita com três campos exatos e projeção com cinco em ambos os canais.

Provas externas: P10, P11, P12.

### E2E-F01-13 · NFR03-AC03

**Aprovado.** Zero marcadores integrais no HTML e DOM, respostas de sucesso/erro, histórico pessoal, dump incluindo fila e diagnósticos.

Provas externas: P11, P09, P13.

### E2E-F01-14 · NFR03-AC04

**Aprovado.** Inventário versionado e amostra de 13 resultados sanitizados examinados, zero ocorrências de caminhos sensíveis e marcadores na seleção.

Provas externas: P08.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. Os hashes correspondem aos arquivos originais.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `org-f01-f04/evaluation.json` | `3a7959a1afb8fbc5865e17ead426fd73ec66f8f9193eef82e5773a31c14dc385` |
| P02 | `org-f01-f04/validacao.json` | `07400b31baa08cfb96e4a7ffab0213d8263f5b338e2efbb652dcbbc93724dd12` |
| P03 | `org-f01-f04/boot.json` | `a746dd79fda4d6fc0c6e7cb4872159abaf361f1c0d5dba2c8cc9d89ec9762760` |
| P04 | `org-f01-f04/identidade.txt` | `2a083b67a16c927950e30069c0435a9d329df3b1f3cfa407a05e364072edd120` |
| P05 | `org-f01-f04/smoke.json` | `d2775da2620cab63918d0b9f793e020ce7772c0474431ad4eccc85911c2536b4` |
| P06 | `org-f01-f04/gates.txt` | `18f9fb830c1b0659f0934f9bcc480e59950df7503563b58e96944a7db3003f0d` |
| P07 | `org-f01-f04/reinicio.txt` | `2ab3b991cacdf682aad1ed2b8e1ca608a0a6c28d82c8361bf998c05cf6a6894d` |
| P08 | `org-f01-f04/audit.json` | `9244df026347de8ccf718d735c0d8f7db9c7d0b159f3163ab894a8ce4bfbacc4` |
| P09 | `org-f01-f04/compra-ui.json` | `64a34c80d04ed759cfb71003f1e334a58ca5be95c34bd55ce36b82719cfef523` |
| P10 | `org-f01-f04/campos.json` | `791e37e9ec44921c7c680154278c77a0ee8e75131bfc7cbe55fd7147985850f1` |
| P11 | `org-f01-f04/http.json` | `68d4af1bb4b928a9922b6fda79e552ad76494aac29b93bde2f3bfee30f7a1d91` |
| P12 | `org-f01-f04/five.json` | `8f5e5c7ff8841c8f68f459d7798185e622c24eb89d1a6f636a79e0df1501c563` |
| P13 | `org-f01-f04/estados.txt` | `fd5344accf21b277095791ad8885373a2368e58a496b6adcb994e6fd4a3ae5e3` |
