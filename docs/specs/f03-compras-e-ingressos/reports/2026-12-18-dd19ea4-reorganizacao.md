# F03 — avaliação intermediária da reorganização

**Data da execução** 18/12/2026 · **Revisão Git** `dd19ea403cdae61dd55822fd68085d0d57879a73`

**Resultado** 8 aprovados, 5 parciais e 5 sem execução entre 18 itens P0D. Aceite humano e verificação pós-merge pendentes.

**Avaliação** Codex, modelo GPT-6 (identificação disponível na sessão), com Python, HTTP, PostgreSQL e Playwright/Chromium em clone limpo e stack exclusiva na porta 21994.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `bfdd2fcf1d86b8983b57bb6d64a68bedab35fdb626fb5a8275f3b3d33c378f84`. O ensaio focado registrou 160 asserções na composição de F02 e F03, além dos testes de navegador. F05 foi observada nas operações compartilhadas.

## Resultados por item

### E2E-RESERVA-01 · F03-AC01

**Parcial.** Compra em rascunho recusada com zero ingressos. Falta recarregar reserva lenta em evento de duas vagas antes de 30 s.

Provas externas: P01, P02, P03.

### E2E-PRECO-01 · F03-AC02

**Aprovado.** Snapshots individuais de 10000, 10000 e 15000 centavos e receita 35000. A edição inválida preservou o registro.

Provas externas: P01, P02, P03.

### E2E-DISPUTA-01 · F03-AC03

**Aprovado.** Duas corridas na última vaga, com web e parceiro vencendo uma vez cada. Cada perdedor recebeu 409. A SPA exibiu Ingressos esgotados.

Provas externas: P01, P02, P05, P06.

### E2E-GATEWAY-01 · F03-AC04

**Parcial.** O rápido confirmou e o lento iniciou pendente. Faltam cartões inválidos e os cinco desfechos no mesmo ensaio.

Provas externas: P01, P02, P03.

### UI-HISTORICO-01 · F03-AC05

**Aprovado.** Duas contas novas compraram pelo navegador e observaram ingressos e códigos distintos, estados pendente e confirmado, históricos separados e retorno ao login após sair.

Provas externas: P04, P07, P08.

### E2E-ESTORNO-01 · F03-AC06

**Aprovado.** Cancelamento repetido estornou o confirmado e cancelou o lento em menos de 10 s. Aos 46,29 s os estados e disponibilidade zero persistiam.

Provas externas: P01, P02, P03.

### E2E-PRIVACIDADE-01 · F03-SEC01

**Aprovado.** Mesmo e-mail nos dois canais. O histórico com seletor de terceiro exibiu somente a compra pessoal. O ticket do parceiro tinha participant_id nulo.

Provas externas: P01, P02, P03.

### E2E-CARTAO-01 · F03-SEC02

**Sem execução.** Pesquisar cartões completos em HTML, JSON, históricos, persistência, jobs e logs.

### E2E-RAJADAS-01 · NFR02-AC01

**Sem execução.** Executar duas rajadas de trinta compras em eventos de cinco vagas e conferir os painéis.

### E2E-CANAIS-01 · NFR02-AC02

**Aprovado.** Os dois sentidos da disputa deixaram um registro e zero vagas em ambas as listagens. A consulta do vencedor coincidiu em ID e código.

Provas externas: P01, P02, P03.

### E2E-TEMPOS-01 · NFR02-AC03

**Parcial.** Observados rápido confirmado e lento pendente. Faltam cinco perfis com medições UTC de criação e transição.

Provas externas: P01, P02, P03.

### E2E-RETORNO-01 · NFR02-AC04

**Aprovado.** Dois callbacks tardios autenticados responderam 204. Painel conservou zero receita e zero vagas após 45 s.

Provas externas: P01, P02, P03.

### E2E-FIXTURES-01 · NFR03-AC01

**Sem execução.** Auditar credenciais de demonstração, configuração distribuída e fixtures.

### E2E-CAMPOS-01 · NFR03-AC02

**Parcial.** Cadastro e compras foram usados. Falta conferir todos os campos de entrada e saída exigidos nos dois canais.

Provas externas: P01, P02, P03.

### E2E-REDACAO-01 · NFR03-AC03

**Sem execução.** Exercitar entradas malformadas e procurar os marcadores em todos os destinos.

### E2E-EVIDENCIA-01 · NFR03-AC04

**Sem execução.** Auditar os arquivos distribuídos e as amostras finais.

### E2E-OPERACAO-01 · F03-AC02, F03-AC06

**Aprovado.** Duas compras parceiras. Check-in do rápido mudou somente seu checkedIn. As duas consultas, os catálogos, a recusa de venda e os seis indicadores foram confrontados. Aos 46,29 s restou um estornado e os demais indicadores em zero.

Provas externas: P01, P02, P03.

### E2E-COMMIT-01 · F03-AC01, F03-AC04

**Parcial.** Callback tardio duplicado respondeu 204 para job cancelado. Faltam erro de commit, reinício isolado do agente e retorno conflitante.

Provas externas: P01, P02, P03.

## Provas externas

Arquivos sanitizados da execução independente em `evidence/reorganizacao-f02-f03/`.

| ID | Arquivo | SHA-256 |
| --- | --- | --- |
| P01 | `resultado.json` | `6c71df6b2875b98cc61cdc76682e11452ece25f21237ad4eb337e138d2379644` |
| P02 | `composed-http.json` | `7dec56f4f269e7b381629789599ab87f3bcfcb71e764e95b70c1ef5f6a729ea0` |
| P03 | `composition.json` | `106bc6321ef97519ba90e2e7d1e46515d882393a31dae4042f437b51eb7bb829` |
| P04 | `x02.json` | `15609888ce78ff7fba3517b65b3797de398388a567799ce7d30782770f3ce3ac` |
| P05 | `ui.json` | `014b3ffa727440ec0131e22c394e71a771d73b69768fdf8e9957c262cf399876` |
| P06 | `sold-out.png` | `e07ddae401ba6c4179b6bd7284fd2da713d6a53e0a04dffc1d2b1e5c2dd13da8` |
| P07 | `x02-0.png` | `5a9ff1b59a5605c8e9fa0c4f52486945cfc5a40587de48466728bbba138f80a3` |
| P08 | `x02-1.png` | `32a34cac37e3b7bccefcd44f8dfb6dad89bd54b4493b6338261b5911c85af47a` |
