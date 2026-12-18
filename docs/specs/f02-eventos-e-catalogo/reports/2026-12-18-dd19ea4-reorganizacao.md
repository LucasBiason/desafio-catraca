# F02 — avaliação intermediária da reorganização

**Data da execução** 18/12/2026 · **Revisão Git** `dd19ea403cdae61dd55822fd68085d0d57879a73`

**Resultado** 4 aprovados, 3 parciais e 4 sem execução entre 11 itens P0D. Aceite humano e verificação pós-merge pendentes.

**Avaliação** Codex, modelo GPT-6 (identificação disponível na sessão), com Python, HTTP, PostgreSQL e Playwright/Chromium em clone limpo e stack exclusiva na porta 21994.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `1017c9fd9ede04d195c2b3bd2f2690fcb119c874e44e052390d63ba6673425c1`. O ensaio focado registrou 160 asserções na composição de F02 e F03, além dos testes de navegador. F05 foi observada nas operações compartilhadas.

## Resultados por item

### E2E-F02-01 · F02-AC01

**Parcial.** A redução da lotação preservou o snapshot. Falta remover cada campo na criação e edição.

Provas externas: P01, P02, P03.

### E2E-F02-02 · F02-AC02

**Aprovado.** Rascunho ausente, oferta publicada nos dois canais, esgotamento visível e nova venda recusada. O cancelamento retirou a oferta dos dois catálogos.

Provas externas: P01, P02, P05, P06.

### E2E-F02-03 · F02-AC03

**Parcial.** O ID da gestão continuou acessível após cancelamento. Falta reabrir dois endereços após novo login do dono.

Provas externas: P01, P02, P03.

### E2E-F02-04 · F02-SEC01

**Sem execução.** Repetir o acesso de outro organizador com a mesma URL e confronto dos dados do dono.

### E2E-F02-05 · NFR03-AC01

**Sem execução.** Auditar as origens das credenciais da distribuição e a seed.

### E2E-F02-06 · NFR03-AC02

**Parcial.** Duas pessoas se cadastraram. Falta conferir campos do formulário e chaves exatas do recibo parceiro.

Provas externas: P01, P02, P03.

### E2E-F02-07 · NFR03-AC03

**Sem execução.** Buscar os cartões sintéticos nos quatro destinos previstos.

### E2E-F02-08 · NFR03-AC04

**Sem execução.** Auditar os arquivos distribuídos e o conjunto de evidências da revisão.

### E2E-F02-09 · F02-AC02

**Aprovado.** Com duas vagas a 10000 centavos, a redução abaixo da ocupação foi recusada sem alteração. A terceira venda após edição custou 15000. Receita de 35000 centavos.

Provas externas: P01, P02, P03.

### E2E-F02-10 · F02-AC02

**Aprovado.** ID, início UTC e preço coincidiram nos dois catálogos. Ambos omitiram o rascunho e o cancelado.

Provas externas: P01, P02, P03.

### E2E-F02-11 · F02-AC03

**Aprovado.** A URL de gestão conservou o evento cancelado. Edição e republicação devolveram 409, e compra parceira devolveu 404 event_not_available com zero vagas.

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
