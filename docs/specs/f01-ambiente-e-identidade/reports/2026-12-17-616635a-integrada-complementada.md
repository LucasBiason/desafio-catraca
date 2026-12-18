# F01 — avaliação integrada complementada

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 13 aprovados · 1 bloqueado entre 14 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A consolidação reúne as avaliações independentes da candidata, os ensaios complementares de F01/F04 e F02/F03 e a reavaliação de gestão de F05.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `1a9bc1b1d2da0e77114f07379e28920f155a1ee8d5c6f3b47dbffe82d14bf9b7`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

A [avaliação integrada inicial](2026-12-17-616635a-integrada-inicial.md) conserva os resultados anteriores à complementação.

## Resultados por item

### E2E-F01-01 · F01-AC01

**Aprovado.** No primeiro boot A e B abriram suas contas de organização em contextos independentes e P apareceu como participante; vitrine e mesma origem testadas.

Provas externas: P02, P03, P04, P05, P06, P07, P08, P09.

### E2E-F01-02 · F01-AC02

**Aprovado.** 42 testes backend e 5 frontend; build, porta livre, zero containers, IDs da seed persistentes.

Provas externas: P10, P11, P12, P13, P14, P15, P16, P17.

### E2E-F01-03 · F01-AC03

**Aprovado.** Cadastro novo e autenticação no navegador; logout 204; cookie anterior recebeu 401; Conta e Gestão encaminharam ao login.

Provas externas: P03, P11, P18, P19, P20, P21, P09.

### E2E-F01-04 · F01-SEC01

**Aprovado.** Campo de papel recusado com 422, mesmo e-mail cadastrado normalmente como participante; após autenticação, Gestão 403 e Acesso restrito.

Provas externas: P03, P09, P22, P23, P24.

### E2E-F01-05 · F01-SEC02

**Aprovado.** Senha incorreta, cookie inválido e revogado recusados. Zero ocorrências nos erros e logs de backend e frontend.

Provas externas: P03, P18.

### E2E-F01-06 · NFR01-AC01

**Aprovado.** Inicialização em volume vazio e checkout limpo: banco, bootstrap, backend e frontend respeitaram a ordem; frontend publicou a única porta (loopback).

Provas externas: P11, P04, P18, P08.

### E2E-F01-07 · NFR01-AC02

**Aprovado.** Três identidades únicas conservaram a assinatura de IDs. Cadastro novo voltou a entrar após down/up.

Provas externas: P11, P12, P13, P15, P16, P17.

### E2E-F01-08 · NFR01-AC03

**Aprovado.** A porta do frontend recusou a conexão e zero containers do projeto estavam ativos.

Provas externas: P11, P15.

### E2E-F01-09 · NFR01-AC04

**Bloqueado.** Na candidata local, gates terminaram com 42 + 5 testes e build verdes.

**Condição de retomada.** Repetir em clone do SHA integrado à main remota quando existir.

Provas externas: P10, P14.

### E2E-F01-10 · NFR01-AC05

**Aprovado.** Compra 0001 na vitrine com 202, histórico recarregado em estado pendente e depois confirmado em 3,47 s.

Provas externas: P25, P12, P26, P27, P28.

### E2E-F01-11 · NFR03-AC01

**Aprovado.** Seed, configuração distribuída, chave de parceiro e README conferidos contra três identidades fictícias e serviços isolados.

Provas externas: P12, P29, P04.

### E2E-F01-12 · NFR03-AC02

**Aprovado.** Cadastro com nome, e-mail e senha, compras web e parceira e igualdade exata dos campos das respostas e da consulta.

Provas externas: P03, P25, P30, P31, P32.

### E2E-F01-13 · NFR03-AC03

**Aprovado.** Marcadores de aprovação, recusa e entrada malformada ausentes de respostas, histórico, HTML, banco incluindo fila e diagnósticos do ambiente sintético.

Provas externas: P12, P03, P31, P26.

### E2E-F01-14 · NFR03-AC04

**Aprovado.** Seleção de distribuição e evidências de homologação inspecionada: nomes protegidos/logs, assinaturas usuais, números sintéticos e chave nas saídas.

Provas externas: P33, P12, P29.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `sdd-v1-integrada.json` | `495191bb4722aee962785fd366dc99fb9f90b70d1f07c5804430c89477492ebb` |
| P02 | `integracao-evaluate/ui.json` | `7253116ff0ebf0264ca671426ac5f6f5fcda85cf5c0ce7d59d3a9dac3b8bc64a` |
| P03 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P04 | `completa-f01-f04/boot.json` | `42fcc4ec02c058fa289d1c55a6ff17c30d1cb56e7119d9b241e220e114bff09b` |
| P05 | `completa-f01-f04/identity-a.png` | `ace987c619f65ec957af7528e41e82271e7807492785703ea64c2060fc912898` |
| P06 | `completa-f01-f04/identity-b.png` | `6944878ed794add5bf6841213e14bc744e1bd1ebb4ba6056d919768e8807a51a` |
| P07 | `completa-f01-f04/identity-p.png` | `a33df5f97b935a3265078cd98bf503a92dc487c2dae04a6a02e5b7e771a9481b` |
| P08 | `completa-f01-f04/vitrine-mobile.png` | `ed969891a7aa48798483b4c5d534bcad0f517fecaf32b26c78303016f3214f55` |
| P09 | `completa-f01-f04/smoke.json` | `d2775da2620cab63918d0b9f793e020ce7772c0474431ad4eccc85911c2536b4` |
| P10 | `integracao-evaluate/gates.txt` | `f0791bae487767f0b412e9e5135376ebe77503ea45ad1e853c0c37cec4d8a5c8` |
| P11 | `integracao-evaluate/persist.txt` | `5c49ff247e9ee01a2b9f7df307a68862b0c9313bde3840a984fd429327b4fe4c` |
| P12 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P13 | `integracao-evaluate/storage-pos-reinicio.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P14 | `completa-f01-f04/integrada-18116-gates.txt` | `f0791bae487767f0b412e9e5135376ebe77503ea45ad1e853c0c37cec4d8a5c8` |
| P15 | `completa-f01-f04/integrada-18116-persist.txt` | `5c49ff247e9ee01a2b9f7df307a68862b0c9313bde3840a984fd429327b4fe4c` |
| P16 | `completa-f01-f04/integrada-18116-storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P17 | `completa-f01-f04/integrada-18116-storage-pos-reinicio.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P18 | `completa-f01-f04/browser.log` | `2a083b67a16c927950e30069c0435a9d329df3b1f3cfa407a05e364072edd120` |
| P19 | `completa-f01-f04/identity-wrapper-test.png` | `d00e4dc6980046cbbdc16f0e0bd679d43ff1172b4e4cc8e2d66282628a2ec5f6` |
| P20 | `completa-f01-f04/logout-account.png` | `ecacd9fb9c90a71b2ed581e55a092b48c35f9bd9705db7b16cb6794350cd5942` |
| P21 | `completa-f01-f04/logout-organizer.png` | `ecacd9fb9c90a71b2ed581e55a092b48c35f9bd9705db7b16cb6794350cd5942` |
| P22 | `completa-f01-f04/participant.txt` | `020a67e77ff53684a31809d6a2ca12adbcdc7f5ac848687688fe73a8371b702e` |
| P23 | `completa-f01-f04/gestao-restrita.png` | `9cddeba5be873d18dcf5515eca2d9bd3d75d1e9ad245053d79a24156cb44d5e9` |
| P24 | `completa-f01-f04/gates.txt` | `6f26d88d8572a1ab1c14bf14b25edf2539250f98e2fcd05fdf85325bc4701d40` |
| P25 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P26 | `completa-f01-f04/compra-ui.json` | `fa9a57d43e254a08996cd4981ee109cd6c1ccd0ba48e55a15c3c357929ef8180` |
| P27 | `completa-f01-f04/compra-pendente.png` | `5cace81dbe22dff44e77d5f77d99c84fc3e6f5e2edbb2aebc2ca0a4f5e1a4443` |
| P28 | `completa-f01-f04/compra-confirmada.png` | `76d604b1b370f6c2a2b78299996c33932244c67d15cf57e06b1ddf4cd737d076` |
| P29 | `completa-f01-f04/auditoria.json` | `f8353d58fb5b979c90d72f42d8415d78f63e00849097d36ce6a283edd3fbc1d1` |
| P30 | `completa-f01-f04/cadastro.png` | `7a05bc480177f73d5cbb8d24c74d54bb866ac17567268f05f44ba00b6a779fbb` |
| P31 | `completa-f01-f04/http-telas.json` | `80f1a068f873495e23b326be7ac1b6df48146b169b8c4af018fbf3ad2e7743fb` |
| P32 | `completa-f01-f04/five.json` | `5a8e83142dcd9c4fba6bd80a6d1d7810e3791b37746a557306a698d9b7640ea2` |
| P33 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
