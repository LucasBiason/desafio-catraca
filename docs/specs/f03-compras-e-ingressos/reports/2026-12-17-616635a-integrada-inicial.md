# F03 — avaliação integrada inicial

**Data da execução** 17/12/2026 · **Revisão Git** `616635aa20850d79b186f86f5aaaa70e6e3f0511`

**Resultado** 1 bloqueado · 17 sem execução integral entre 18 itens P0D. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. A matriz registra a execução independente desta revisão.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `bfdd2fcf1d86b8983b57bb6d64a68bedab35fdb626fb5a8275f3b3d33c378f84`. O validador `evaluation_manifest.py` confirmou a estrutura do manifesto P01, os hashes e o vínculo com a revisão avaliada. O manifesto mantém o estado geral `pending`.

## Resultados por item

### E2E-RESERVA-01 · F03-AC01

**Não executado integralmente.** Compra indevida no rascunho recusada; compras válidas começaram pendentes.

**Condição de retomada.** Executar a sequência exata do item, comparar contagem/vagas e recarga na janela lenta; para COMMIT simular rollback e repetição.

Provas externas: P02.

### E2E-PRECO-01 · F03-AC02

**Não executado integralmente.** A receita histórica e X09 foram exercitados.

**Condição de retomada.** Para PRECO, comprovar por ingresso os centavos e a sequência de capacidade; para OPERACAO registrar checkedIn dos dois ingressos, catálogos e todas as leituras nos dois instantes.

Provas externas: P02, P03.

### E2E-DISPUTA-01 · F03-AC03

**Não executado integralmente.** Uma corrida web e parceiro teve um vencedor.

**Condição de retomada.** Repetir com a ordem oposta e consultar recibo/código do vencedor em cada caso.

Provas externas: P02.

### E2E-GATEWAY-01 · F03-AC04

**Não executado integralmente.** Foram feitas compras nos cinco perfis.

**Condição de retomada.** Executar todos os casos de comprimento e caracteres ou, para COMMIT, falha entre gravação/commit, reinício do Agente e resultados conflitantes.

Provas externas: P02, P04.

### UI-HISTORICO-01 · F03-AC05

**Não executado integralmente.** Novo participante viu seu ingresso, e a outra conta não.

**Condição de retomada.** Registrar as duas contas e histórico no navegador antes e depois do pagamento e logout.

Provas externas: P04.

### E2E-ESTORNO-01 · F03-AC06

**Não executado integralmente.** Após cancelamento, rápida estornada e lenta cancelada aos 45 s.

**Condição de retomada.** Para ESTORNO repetir cancelamento e conferir painel; para OPERACAO completar ambos os ingressos, catálogos e indicadores em cada instante.

Provas externas: P02, P03.

### E2E-PRIVACIDADE-01 · F03-SEC01

**Não executado integralmente.** A segunda conta não viu a compra pessoal da primeira.

**Condição de retomada.** Disputar explicitamente seletor de histórico e email simultaneamente pessoal e parceiro e comparar respostas.

Provas externas: P04.

### E2E-CARTAO-01 · F03-SEC02

**Não executado integralmente.** Nenhum dos cinco marcadores no dump ou logs.

**Condição de retomada.** Verificar HTML/JSON, histórico e todos os erros com marcadores identificáveis.

Provas externas: P05.

### E2E-RAJADAS-01 · NFR02-AC01

**Bloqueado.** X05/X09 na candidata local: duas rajadas 5/25 e cinco confirmados por evento até dez segundos.

**Condição de retomada.** Repetir a etapa explicitamente pós-merge na revisão integrada remota.

Provas externas: P02.

### E2E-CANAIS-01 · NFR02-AC02

**Não executado integralmente.** Um vencedor, um conflito e zero vagas nos dois catálogos.

**Condição de retomada.** Correlacionar código e ID do único vencedor com sua consulta na API e contagem no domínio.

Provas externas: P02.

### E2E-TEMPOS-01 · NFR02-AC03

**Não executado integralmente.** Cinco perfis conferidos por consulta periódica e durações no banco.

**Condição de retomada.** Adicionar instantes UTC por amostra/submissão/transição ao artefato exigido pelo item F03.

Provas externas: P02, P05.

### E2E-RETORNO-01 · NFR02-AC04

**Não executado integralmente.** Estados preservados aos 45 s pelo worker real.

**Condição de retomada.** Completar a entrega duplicada do resultado pelo contrato privado e reconciliar o painel.

Provas externas: P02, P03.

### E2E-FIXTURES-01 · NFR03-AC01

**Não executado integralmente.** Contagem da seed no banco identificou três contas.

**Condição de retomada.** Inspecionar toda a configuração distribuída, amostras e fixtures na revisão, relacionando as origens de cada credencial.

Provas externas: P05.

### E2E-CAMPOS-01 · NFR03-AC02

**Não executado integralmente.** Cadastro e compras nos dois canais tiveram sucesso.

**Condição de retomada.** Capturar campos visíveis do cadastro e validar igualdade exata das chaves das respostas, inclusive consulta.

Provas externas: P04, P02.

### E2E-REDACAO-01 · NFR03-AC03

**Não executado integralmente.** Nenhum dos cinco números sintéticos apareceu no dump com filas ou logs; campos inválidos testados.

**Condição de retomada.** Pesquisar os marcadores em HTML, JSON e histórico também, incluindo entrada JSON truncada.

Provas externas: P05, P04.

### E2E-EVIDENCIA-01 · NFR03-AC04

**Não executado integralmente.** As evidências agregadas apresentam dados sintéticos e contagens.

**Condição de retomada.** Auditar separadamente toda a seleção de arquivos de distribuição e evidência da candidata contra o contrato.

Provas externas: P06, P05.

### E2E-OPERACAO-01 · F03-AC02

**Não executado integralmente.** A receita histórica e X09 foram exercitados.

**Condição de retomada.** Para PRECO, comprovar por ingresso os centavos e a sequência de capacidade; para OPERACAO registrar checkedIn dos dois ingressos, catálogos e todas as leituras nos dois instantes.

Provas externas: P02, P03.

### E2E-OPERACAO-01 · F03-AC06

**Não executado integralmente.** Após cancelamento, rápida estornada e lenta cancelada aos 45 s.

**Condição de retomada.** Para ESTORNO repetir cancelamento e conferir painel; para OPERACAO completar ambos os ingressos, catálogos e indicadores em cada instante.

Provas externas: P02, P03.

### E2E-COMMIT-01 · F03-AC01

**Não executado integralmente.** Compra indevida no rascunho recusada; compras válidas começaram pendentes.

**Condição de retomada.** Executar a sequência exata do item, comparar contagem/vagas e recarga na janela lenta; para COMMIT simular rollback e repetição.

Provas externas: P02.

### E2E-COMMIT-01 · F03-AC04

**Não executado integralmente.** Foram feitas compras nos cinco perfis.

**Condição de retomada.** Executar todos os casos de comprimento e caracteres ou, para COMMIT, falha entre gravação/commit, reinício do Agente e resultados conflitantes.

Provas externas: P02, P04.

## Índice das provas externas

Os identificadores referem-se ao acervo externo de avaliação. A tabela registra os nomes relativos e os hashes dos originais. O repositório publica apenas este relatório sanitizado.

| ID | Referência externa | SHA-256 |
|---|---|---|
| P01 | `integracao-evaluate/sdd-v1.json` | `c7df3e2fd7654ea4a6956cf617fc3cb435bd436c758b9c9fd20a765695823369` |
| P02 | `integracao-evaluate/real.json` | `7b84bdeba896683f7ce54e20ed8fed201d4d347a307ea884df69358b6bbc97fd` |
| P03 | `integracao-evaluate/x09-ui.json` | `1eb0087426f1f42ff21a7a3c4c1167d67cba78ed5f5f599a73e622b4cc7e63af` |
| P04 | `integracao-evaluate/acl.json` | `6c3161fed911f07fd5fb165a3e3dd01a1dd5c77177c8d65e5726aa106ef35e7b` |
| P05 | `integracao-evaluate/storage.txt` | `c5d4ccdc55a53a2b0e1247ce004034da04ee399d53b63a1ff913ac2655e6948b` |
| P06 | `integracao-evaluate/manifesto.json` | `ae2093951e4bdeb93c05b1a46975b1ed42b997e74b74656e8b808683ecb00084` |
