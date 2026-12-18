# F05 — avaliação intermediária da reorganização

**Data da execução** 18/12/2026 · **Revisão Git** `dd19ea403cdae61dd55822fd68085d0d57879a73`

**Resultado** 3 aprovados, 5 parciais e 6 sem execução entre 14 itens P0D. Aceite humano e verificação pós-merge pendentes.

**Avaliação** Codex, modelo GPT-6 (identificação disponível na sessão), com Python, HTTP, PostgreSQL e Playwright/Chromium em clone limpo e stack exclusiva na porta 21994.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `ea6a4dff44656796ec1291e652e2d28a2f03ae28373833a792066b4db6de733e`. O ensaio focado registrou 160 asserções na composição de F02 e F03, além dos testes de navegador. F05 foi observada nas operações compartilhadas.

## Resultados por item

### E2E-GESTAO-01 · F05-AC01

**Parcial.** Check-in do rápido retornou Entrada liberada. Faltam as outras quatro mensagens, precedência e disputa pelo mesmo código.

Provas externas: P01, P02, P03.

### E2E-GESTAO-02 · F05-AC02

**Aprovado.** Evento publicado cancelado, retirado dos dois catálogos. Edição e republicação receberam 409 e nova compra 404. Confirmado e pendente viraram estornado e cancelado, inclusive aos 46,29 s.

Provas externas: P01, P02, P03.

### E2E-GESTAO-03 · F05-AC03

**Parcial.** Receita de 35000 centavos conferida após três vendas. Faltam os seis indicadores nas três leituras desse mesmo evento após entrada e cancelamento.

Provas externas: P01, P02, P03.

### E2E-GESTAO-04 · F05-AC04

**Sem execução.** Repetir leitura e mutações como dono, outra organização, participante e visitante.

### E2E-GESTAO-05 · F05-AC05

**Parcial.** O dono consultou a gestão após cancelamento. Falta exercer os cinco controles da mesma página pelo navegador.

Provas externas: P01, P02, P03.

### E2E-GESTAO-06 · F05-SEC01

**Sem execução.** Verificar titularidade e CSRF para cada operação, com snapshots de controle.

### E2E-GESTAO-07 · NFR02-AC01

**Sem execução.** Rodar as duas rajadas de trinta compras e aferir confirmação em até 10 s.

### E2E-GESTAO-08 · NFR02-AC02

**Aprovado.** Duas corridas sincronizadas por última vaga, com uma vitória de cada canal. Houve uma única reserva por evento e zero vagas nos dois catálogos.

Provas externas: P01, P02, P03.

### E2E-GESTAO-09 · NFR02-AC03

**Parcial.** Rápido e lento observados. Faltam medições para todos os cinco perfis do simulador.

Provas externas: P01, P02, P03.

### E2E-GESTAO-10 · NFR02-AC04

**Aprovado.** Rápido estornado e lento cancelado antes de 10 s. A consulta aos 46,29 s e dois callbacks tardios preservaram estados e indicadores.

Provas externas: P01, P02, P03.

### E2E-GESTAO-11 · NFR03-AC01

**Sem execução.** Inspecionar seed, README e configuração distribuída.

### E2E-GESTAO-12 · NFR03-AC02

**Parcial.** Compras e cadastro exercitados. Falta conferir a lista exata de campos das respostas.

Provas externas: P01, P02, P03.

### E2E-GESTAO-13 · NFR03-AC03

**Sem execução.** Exercitar cartão inválido e malformado e pesquisar os marcadores em todas as superfícies.

### E2E-GESTAO-14 · NFR03-AC04

**Sem execução.** Inspecionar a seleção final da distribuição e das evidências.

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
