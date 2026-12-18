<p align="center">
  <img src="branding/banner.svg" alt="Catraca, eventos e ingressos" width="100%">
</p>

# Catraca

A Catraca reúne publicação de eventos, emissão de ingressos e check-in para pequenos organizadores. A vitrine permite criar uma conta de participante, comprar ingressos e consultar o histórico. O organizador publica, edita, cancela e acompanha os indicadores de seus eventos. Parceiros utilizam uma API de venda e consulta.

## Stack

React 19 · TypeScript · Tailwind CSS · Nginx · Python 3.13 · FastAPI · PostgreSQL 16 · Alembic · Docker Compose.

O frontend React usa tokens e componentes no padrão Synapse UI. O Nginx serve a interface e encaminha a API para o backend FastAPI. O backend controla sessões, papéis e dados no PostgreSQL. O Agente de pagamentos simula aprovações e recusas por meio de uma interface interna, com processo e imagem independentes.

## Arquitetura

A API centraliza as regras dos canais web e parceiro. Cada compra bloqueia a linha do evento no PostgreSQL, confere as vagas e persiste o ingresso pendente e o trabalho de pagamento na mesma transação. A operação preserva o preço vigente na reserva. Assim, compras simultâneas não ultrapassam a capacidade.

O Agente consulta os trabalhos vencidos em rede privada e envia resultados idempotentes ao backend. O processamento pode continuar após reinício. O cancelamento de um evento encerra vendas, estorna ingressos confirmados e cancela os pendentes; retornos tardios preservam os estados finais.

Consulte a [arquitetura completa](docs/design/architecture.md) e as [especificações](docs/specs/).

## Como rodar

Use Git e Docker com Compose v2. Execute na raiz do repositório.

```sh
./project config
./project up
./project ps
./project gates
./project e2e
./project down
```

O endereço local padrão é `http://127.0.0.1:8000/`. Para escolher outro projeto e porta, use o mesmo prefixo em toda a sessão.

```sh
export COMPOSE_PROJECT_NAME=catraca-validacao CATRACA_PORT=18082
./project up
./project logs backend
```

O executável `./project` opera o Compose em `infra/compose.yaml`. Os gates verificam os três microsserviços, com banco temporário exclusivo para os testes do Backend. Node e Python são executados no Docker.

Para trabalhar com duas instâncias ao mesmo tempo, use nomes Compose e portas distintos. Abra cada uma em um perfil de navegador separado para que os cookies de sessão do mesmo host não se sobreponham.

As jornadas de QA executam com `./project e2e` em um cluster descartável, separado do ambiente de uso. O Playwright abre um Chromium real e percorre cadastro, retorno ao evento após autenticação, publicação, compra, confirmação assíncrona, check-in, cancelamento, estorno, disputa da última vaga e API de parceiros. Os testes de cada serviço continuam em seu diretório.

### Operação individual dos microsserviços

Cada serviço tem seu Dockerfile, entrypoint, Compose, Makefile e testes no próprio diretório.

| Serviço | Comandos | Endereço padrão |
| --- | --- | --- |
| Backend | `cd services/backend && make up` | `http://127.0.0.1:8000` |
| Frontend | `cd services/frontend && make up` | `http://127.0.0.1:8081` |
| Agente de pagamentos | `cd services/payment_agent && make up` | Sem porta de entrada |

Execute `make gates`, `make ps`, `make logs` e `make down` no diretório do serviço correspondente. O Frontend usa a variável `BACKEND_ADDRESS` e o Agente usa `PAYMENT_JOBS_URL` para selecionar a API. A execução individual permite fornecer um backend acessível por meio dessas variáveis. No Linux, para conectar serviços de projetos Compose independentes, configure o `BACKEND_BIND_ADDRESS` do Backend para um endereço da rede local do Docker acessível aos outros containers. O padrão do Backend conserva o bind em loopback. Para uma jornada completa, use o cluster integrado, com redes privadas e apenas a porta do Frontend publicada.

### Contas de demonstração

Abra a vitrine em `http://127.0.0.1:8000/` e selecione **Entrar**. Estas três contas sintéticas usam a senha pública de laboratório `Catraca-Demo-Local!`.

| Conta | E-mail | Papel |
| --- | --- | --- |
| Organização A | a@example.org | Organizador |
| Organização B | b@example.org | Organizador |
| Participante P | p@example.org | Participante |

O Compose espera a conexão TCP do PostgreSQL e executa as migrações e a seed no serviço `bootstrap`. Após sua conclusão, sobe o backend e espera o healthcheck antes de iniciar o agente e publicar o frontend em loopback. Backend, agente e banco são acessados pelas redes internas do Compose. O agente acessa somente a API privada de pagamentos. `./project down` encerra os serviços e conserva o volume de dados. Os gates usam um PostgreSQL temporário separado. As credenciais do Compose são de laboratório.

### Jornada de demonstração

1. Entre com a conta A e abra **Gestão → Meus eventos**. Selecione **Novo evento** para abrir o formulário, informe início futuro, local, lotação e preço, e crie o rascunho. A tabela apresenta os eventos da organização, com seus status e ações. Selecione **Editar** na linha do evento para alterar os dados. Após salvar, a lista é reaberta com os valores atualizados. Abra o detalhe para publicar.
2. Em outro perfil de navegador, abra a vitrine como visitante e selecione o evento. Entre com uma conta de participante ou faça o cadastro seguido de login. Você retorna ao detalhe do mesmo evento, pode comprar uma vaga e acompanhar a situação em Meus ingressos.
3. Volte à conta A e recarregue a gestão. Confira os indicadores e registre a entrada pelo código do ingresso confirmado.
4. Cancele o evento para observar o encerramento das vendas e os estornos.

O pagamento usa cartões fictícios de 16 dígitos e os seguintes resultados, definidos pelos quatro últimos dígitos.

| Final | Resultado | Janela |
| --- | --- | --- |
| `0001` | Confirmado | 2–5 s |
| `0002` | Recusado | 2–5 s |
| `0003` | Confirmado | 30–40 s |
| `0004` | Recusado | 30–40 s |
| Outros | Recusado | 2–5 s |

O número integral é usado somente para classificar a simulação. Utilize dados fictícios em todas as operações.

## Artefatos do projeto

| Caminho | Conteúdo |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Instruções de operação e fluxo de desenvolvimento. |
| [project](project) · [infra/](infra/) | Comandos de homologação e composição do cluster completo. |
| [services/](services/) | Código e operação independente dos três microsserviços. |
| [tests/e2e/](tests/e2e/) | Jornadas de QA em navegador real com Playwright. |
| [services/backend/](services/backend/) | API FastAPI, migrações, domínio, testes e operação própria. |
| [services/frontend/](services/frontend/) | Interface React, Nginx, testes e operação própria. |
| [services/payment_agent/](services/payment_agent/) | Simulador assíncrono independente, testes e operação própria. |
| [Arquitetura](docs/design/architecture.md) | Divisão de responsabilidades, redes e fluxos entre serviços. |
| [CI](.github/workflows/ci.yml) | Gates e verificação de subida a cada PR ou atualização da `main`. |
| [branding/](branding/) | Identidade visual da Catraca. |

O [PRD](docs/prd/index.md) e as [especificações](docs/specs/) registram os contratos de produto. O clone e os gates dependem somente dos arquivos públicos deste repositório e do Docker.

## Ondas e avaliações

O [estado do projeto](docs/project-state.json) registra a revisão avaliada, os resultados automáticos, o aceite humano e o caminho do relatório mais recente por feature. As referências de arquivos no estado são relativas à raiz do repositório.

| Onda | Feature | Artefatos | Avaliação integrada de 17/12 | PR |
| --- | --- | --- | --- | --- |
| 1 | F01 · Ambiente e identidade | [Spec](docs/specs/f01-ambiente-e-identidade/spec.md) · [Plano](docs/specs/f01-ambiente-e-identidade/plan.md) · [Contrato](docs/specs/f01-ambiente-e-identidade/contract.md) | [13/14 itens](docs/specs/f01-ambiente-e-identidade/reports/2026-12-17-616635a-integrada-complementada.md) | [#1](https://github.com/LucasBiason/desafio-catraca/pull/1) |
| 2 | F02 · Eventos e catálogo | [Spec](docs/specs/f02-eventos-e-catalogo/spec.md) · [Plano](docs/specs/f02-eventos-e-catalogo/plan.md) · [Contrato](docs/specs/f02-eventos-e-catalogo/contract.md) | [11/11 itens](docs/specs/f02-eventos-e-catalogo/reports/2026-12-17-616635a-integrada-complementada.md) | [#2](https://github.com/LucasBiason/desafio-catraca/pull/2) |
| 3 | F03 · Compras e ingressos | [Spec](docs/specs/f03-compras-e-ingressos/spec.md) · [Plano](docs/specs/f03-compras-e-ingressos/plan.md) · [Contrato](docs/specs/f03-compras-e-ingressos/contract.md) | [17/18 itens](docs/specs/f03-compras-e-ingressos/reports/2026-12-17-616635a-integrada-complementada.md) | [#3](https://github.com/LucasBiason/desafio-catraca/pull/3) |
| 4 | F04 · API de parceiros | [Spec](docs/specs/f04-api-de-parceiros/spec.md) · [Plano](docs/specs/f04-api-de-parceiros/plan.md) · [Contrato](docs/specs/f04-api-de-parceiros/contract.md) | [14/14 itens](docs/specs/f04-api-de-parceiros/reports/2026-12-17-616635a-integrada-complementada.md) | [#4](https://github.com/LucasBiason/desafio-catraca/pull/4) |
| 4 | F05 · Operação do organizador | [Spec](docs/specs/f05-operacao-do-organizador/spec.md) · [Plano](docs/specs/f05-operacao-do-organizador/plan.md) · [Contrato](docs/specs/f05-operacao-do-organizador/contract.md) | [14/14 itens](docs/specs/f05-operacao-do-organizador/reports/2026-12-17-616635a-integrada-complementada.md) | [#5](https://github.com/LucasBiason/desafio-catraca/pull/5) |

Na onda 4, F04 e F05 partem da mesma revisão da F03. Os commits de F04 ocorreram entre 22h07min02s e 22h09min51s de 17/12/2026 e os de F05 entre 22h09min14s e 22h16min55s, no horário de Brasília. O histórico dos PRs permite confirmar a sobreposição.

A avaliação foi executada por um agente independente, em worktrees e instâncias Docker isoladas, com dados sintéticos. Os relatórios de 17/12/2026 preservam três registros por feature: a avaliação da branch, a integrada inicial e a integrada complementada. Cada novo ciclo acrescenta um relatório e atualiza o estado; os relatórios anteriores conservam seu conteúdo.

Na candidata integrada `616635a`, 69 de 71 itens da matriz passaram. A reavaliação independente de 18/12 na revisão intermediária `dd19ea4` foi registrada em cinco relatórios adicionais, com os itens executados e os pendentes identificados individualmente no estado. Os dois itens E2E-F01-09 e E2E-RAJADAS-01 e a verificação adicional X09-MAIN aguardam a execução sobre a main remota integrada. Os gates executaram 42 testes Python, 5 testes frontend e o build. Na reorganização `40803e8` de 18/12, uma nova avaliação independente em checkout limpo confirmou 42 testes de Backend, cinco de Frontend, três do Agente, build, lint e duas jornadas Playwright. A correção da jornada de compra na revisão `6d9a696` acrescentou três itens ao contrato (74 no total) e passou nos três novos itens após avaliação independente, com quatro cenários Playwright. Os relatórios correspondentes preservam as revisões anteriores. Na revisão `0573df7`, a [avaliação da gestão de eventos](docs/specs/f02-eventos-e-catalogo/reports/2026-12-18-0573df7-listagem.md) aprovou o novo item E2E-F02-13 (75 itens no contrato), com cinco cenários Playwright, cinco verificações suplementares e os gates dos três serviços aprovados. A revisão `e9012d1` aprovou novamente E2E-F02-13 para o [retorno automático após edição](docs/specs/f02-eventos-e-catalogo/reports/2026-12-18-e9012d1-retorno-edicao.md), com cinco cenários Playwright e três verificações suplementares. O aceite humano da F01 está registrado. As demais homologações, os merges e a avaliação da matriz completa em clone limpo de main permanecem pendentes.

### API de parceiros

No ambiente de demonstração, envie o cabeçalho `X-Api-Key: catraca-parceiro-demo`. O backend também aceita a variável de ambiente `PARTNER_API_KEY` para configurar a chave. A autenticação vale para as três operações.

| Operação | Resultado |
| --- | --- |
| `GET /api/partner/events` | Eventos publicados, preço em centavos e vagas disponíveis. |
| `POST /api/partner/events/{eventId}/purchases` | Envie JSON com `buyerEmail` e `cardNumber` (string com 16 dígitos fictícios). O aceite retorna 202 com o ingresso pendente. |
| `GET /api/partner/tickets/{ticketId}` | Consulte o estado do pagamento e o indicador histórico de check-in. |

Para listar ofertas locais, execute `curl -H 'X-Api-Key: catraca-parceiro-demo' http://127.0.0.1:8000/api/partner/events`. Cada POST aceito cria um novo ingresso.
