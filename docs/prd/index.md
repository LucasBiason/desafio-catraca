# PRD — Catraca

## 1. Sumário executivo

**PRD aprovado em 17/12/2026.** A Catraca permite organizar um evento pequeno, abrir vendas pela web e por parceiros e conferir ingressos na entrada. Uma venda em qualquer canal deve ocupar a mesma vaga que aparece para o organizador. O MVP roda localmente com pagamento simulado.

A fundação separa o frontend React e a API FastAPI em serviços Docker Compose com imagens próprias. O frontend aplica os padrões de design do Synapse UI. O executável `./project` oferece a interface de operação integrada. O entrypoint do Backend define os modos de serviço, inicialização do banco e verificação. O aceite das jornadas de produto depende da homologação descrita abaixo. A [arquitetura](../design/architecture.md) descreve as fronteiras operacionais.

## 2. Problema e oportunidade

Quando dois compradores disputam a última vaga, a portaria precisa poder confiar nos dois canais de venda. Quando um evento é cancelado, o mesmo fato precisa fechar as vendas, bloquear a entrada e corrigir a receita. A oportunidade é oferecer ao pequeno organizador uma visão verificável do evento desde o rascunho até a última entrada. Ainda não há medição de vendas reais ou desempenho em produção.

## 3. Público-alvo

| Pessoa ou sistema | Trabalho que precisa realizar |
| --- | --- |
| Visitante | Encontrar eventos à venda e decidir se quer se cadastrar. |
| Participante | Criar conta, comprar uma vaga e apresentar seu código na portaria. |
| Organizador | Preparar e operar os eventos de que é dono, inclusive ao abrir diretamente um endereço de gestão. |
| Parceiro | Descobrir disponibilidade e emitir ou consultar um ingresso por uma API autenticada. |
| Equipe de homologação | Reproduzir cada resultado em um ambiente limpo e confrontá-lo com o contrato. |

## 4. Objetivos e métricas de sucesso

| Objetivo | Métrica e método | Alvo de homologação |
| --- | --- | --- |
| Respeitar a lotação | Contagem de respostas por rajada de 30 compras | 5 aceites, 25 recusas por falta de vaga, em cada um de dois eventos com 5 lugares. |
| Encerrar vendas e ingressos | Tempo desde o cancelamento até observar estornos e cancelamentos | Até 10 s. Retorno tardio conserva o resultado. |
| Conservar o preço pago | Somar os valores confirmados depois de uma edição | Duas vendas de R$ 100 e uma de R$ 150 rendem R$ 350. |
| Reproduzir a operação | Executar a sequência completa em clone limpo | Cumprir os 18 passos e conferir a evidência independente de cada feature. |

Os métodos de verificação constam de [ambiente reproduzível](non-functional/NFR01-ambiente-reproduzivel.md), [integridade e tempos](non-functional/NFR02-integridade-e-tempos.md) e [proteção de dados](non-functional/NFR03-protecao-de-dados.md).

## 5. Histórias de usuário

- [F01](functional/F01-ambiente-e-identidade.md) — Como visitante, quero criar minha conta para comprar e voltar a consultar meus ingressos.
- [F02](functional/F02-eventos-e-catalogo.md) — Como organizador, quero preparar o evento em privado e escolher quando abrir as vendas.
- [F03](functional/F03-compras-e-ingressos.md) — Como comprador, quero saber se consegui a vaga enquanto aguardo o pagamento e consultar o resultado depois.
- [F04](functional/F04-api-de-parceiros.md) — Como parceiro, quero vender a partir do meu sistema com a disponibilidade atual da vitrine.
- [F05](functional/F05-operacao-do-organizador.md) — Como organizador, quero liberar uma entrada uma só vez e conferir o público e a receita do evento.

## 6. Funcionalidades

| ID | Funcionalidade | Domínio | Onda | Prioridade | Cerimônia | Arquivo |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | Ambiente e identidade | Fundação | 1 | 1 | full | [F01](functional/F01-ambiente-e-identidade.md) |
| F02 | Eventos e catálogo | Eventos | 2 | 1 | full | [F02](functional/F02-eventos-e-catalogo.md) |
| F03 | Vagas, compras e ingressos | Vendas | 3 | 1 | full | [F03](functional/F03-compras-e-ingressos.md) |
| F04 | API de parceiros | Integrações | 4 | 1 | full | [F04](functional/F04-api-de-parceiros.md) |
| F05 | Operação do organizador | Gestão | 4 | 1 | full | [F05](functional/F05-operacao-do-organizador.md) |

Cada feature requer especificação, plano incremental e contrato verificável próprios. A arquitetura de persistência, a garantia de lotação e o mecanismo de pagamento assíncrono serão detalhados nas especificações técnicas.

## 7. Fora do escopo

O MVP se limita ao ambiente local. Ficam fora da entrega pagamentos reais, notificações, aplicativo móvel, critérios de acabamento visual e atualização em tempo real. Recarregar a página é suficiente para consultar um novo estado. O teste aceita qualquer fuso e usa datas com margem de pelo menos um dia.

Não há cadastro público de organizadores, mapas de assentos, compras em lote nem cancelamento ou transferência pelo participante.

## 8. Grafo de dependências

| ID | Dependências | Onda |
| --- | --- | --- |
| F01 | Nenhuma | 1 |
| F02 | F01 | 2 |
| F03 | F01, F02 | 3 |
| F04 | F02, F03 | 4 |
| F05 | F01, F02, F03 | 4 |

### Fundação

F01 prepara identidades e dados de demonstração, o frontend público em loopback, o backend e o banco em rede interna. A preparação do esquema e da seed precede o backend. O frontend encaminha as chamadas à API na mesma origem. O papel e a identidade fornecidos aqui sustentam a privacidade das compras e a gestão exclusiva do dono. F03 introduz o Agente como serviço de simulação assíncrona de pagamentos, com imagem e processo próprios. O Backend persiste as compras e os trabalhos de pagamento. O Agente consulta trabalhos e entrega resultados por uma interface privada do Backend.

### Ondas de execução

1. Preparar os serviços, as contas e a interface React. Verificar entrada, saída, gates e nova subida pelos comandos documentados.
2. Entregar eventos com titular, publicação e catálogo. Verificar o ciclo do rascunho à oferta.
3. Entregar a compra compartilhada. Demonstrar reserva, preços históricos e transições antes de abrir as branches seguintes.
4. Implementar F04 e F05 em paralelo, em branches separadas a partir da mesma base integrada. Cada agente usa os contratos anteriores. Depois dos dois merges, exercitar uma venda de parceiro até o painel, o check-in e o cancelamento.

### Legenda de prioridades

Prioridade 1 significa indispensável ao MVP. A onda indica quando os contratos de entrada ficam disponíveis.

### Diagrama

```mermaid
flowchart TD
    F01 --> F02
    F01 --> F03
    F02 --> F03
    F02 --> F04
    F03 --> F04
    F01 --> F05
    F02 --> F05
    F03 --> F05
```

## 9. Critérios de aceite

- [F01](functional/F01-ambiente-e-identidade.md#critérios-de-aceite) comprova ambiente reproduzível e sessão com privilégios de participante.
- [F02](functional/F02-eventos-e-catalogo.md#critérios-de-aceite) comprova validação, publicação e gestão pelo titular.
- [F03](functional/F03-compras-e-ingressos.md#critérios-de-aceite) comprova ocupação, estados, histórico e efeitos do preço.
- [F04](functional/F04-api-de-parceiros.md#critérios-de-aceite) comprova o contrato das três rotas e sua precedência de erros.
- [F05](functional/F05-operacao-do-organizador.md#critérios-de-aceite) comprova entrada, cancelamento, painel e isolamento da gestão.

### Integração entre funcionalidades

| ID | Origem → destino | Prova de integração | Critérios |
| --- | --- | --- | --- |
| X01 | F01 → F02 | A publica um evento. B entra com outra identidade e não o encontra na lista ou pela URL. | F01-AC01, F02-AC03, F02-SEC01 |
| X02 | F01 → F03 | Participante novo compra na vitrine e vê o ingresso somente em sua conta. | F01-AC03, F03-AC05 |
| X03 | F02 → F03 | Tentar comprar um rascunho, publicar e comprar. Alterar preço e lotação com ingressos ocupando vagas. | F02-AC02, F03-AC01, F03-AC02 |
| X04 | F02 → F04 | Confrontar a vitrine e a listagem autenticada no rascunho, após publicar e após cancelar. Conferir identificação, início e preço. | F02-AC02, F04-AC02 |
| X05 | F03 → F04 | Compra de parceiro reduz as vagas da vitrine. Consultar ingressos dos dois canais e reproduzir as duas rajadas. | F03-AC01, F03-AC03, F04-AC03, F04-AC04, F04-AC05 |
| X06 | F01 → F05 | A acessa sua gestão. Participante e visitante não leem dados nem executam ações pelo endereço. | F01-AC01, F05-AC04 |
| X07 | F02 → F05 | Abrir a URL do evento, cancelar e tentar editar, vender e republicar. | F02-AC03, F05-AC02, F05-AC05 |
| X08 | F03 → F05 | Conferir valores pagos no painel e validar entrada por código. Cancelar com ingressos confirmados e pendentes e reconciliar o painel após retorno tardio. | F03-AC02, F03-AC06, F05-AC01, F05-AC02, F05-AC03 |
| X09 | Integração pós-merge de F04 e F05 | Em main, comprar pela API com aprovação rápida e lenta. Fazer check-in do confirmado, ler checkedIn na API e conferir o painel. Cancelar antes do retorno lento. Consultar os dois ingressos, a remoção nos dois catálogos e os indicadores finais. Conferir também o painel das duas rajadas. | F04-AC02, F04-AC03, F04-AC04, F04-AC05, F05-AC01, F05-AC02, F05-AC03 |

### Rastreabilidade das regras de produto

| Regra | Resultado verificável | Critérios de aceite |
| --- | --- | --- |
| R01 | Dados completos e início futuro na criação e na edição | F02-AC01 |
| R02 | Rascunho inicial. Só publicado e não cancelado aparece ou vende | F02-AC02, F03-AC01, F04-AC02, F04-AC03, F05-AC02 |
| R03 | Lotação respeita a ocupação e cada compra preserva o preço original | F03-AC02, F05-AC03 |
| R04 | Uma URL de gestão por evento concentra as ações e o painel | F02-AC03, F05-AC05 |
| R05 | Pendentes e confirmados ocupam vaga. Cancelado tem zero disponíveis | F03-AC01, F03-AC02, F03-AC06, F04-AC02, F05-AC03 |
| R06 | Uma compra, um ingresso pendente e resposta antes do gateway | F03-AC01, F03-AC04, F04-AC03 |
| R07 | Esgotamento coerente e nenhuma sobrevenda sob concorrência | F03-AC03, F04-AC03, F04-AC05 |
| R08 | Aprovação confirma e recusa libera vaga | F03-AC04, F04-AC04 |
| R09 | Código único e histórico dos ingressos do participante | F03-AC05, F04-AC03, F04-AC04 |
| R10 | Precedência e mensagens exatas no check-in | F05-AC01 |
| R11 | Cancelamento irreversível, transições em até 10 s e imunidade a retorno tardio | F03-AC06, F05-AC02 |
| R12 | Seis indicadores consistentes para compras dos dois canais | F04-AC05, F05-AC03 |
| R13 | Gestão disponível exclusivamente ao organizador dono | F02-SEC01, F05-AC04, F05-SEC01 |

### Homologação independente em clone limpo

WEB e API designam os endereços informados no README. Os valores abaixo são resultados esperados, ainda sujeitos a teste.

1. Clonar main em pasta vazia. Executar a subida do README e abrir WEB com a seed pronta.
2. Como A, criar E1 para o mês seguinte, com duas vagas a R$ 100. Sem publicar, conferir ausência na vitrine deslogada e na listagem autenticada da API.
3. Como A, tentar criar evento com data de ontem e verificar a rejeição.
4. Publicar E1. Conferir nas duas listagens e guardar seu ID. Na API, verificar availableSeats 2 e priceCents 10000.
5. Cadastrar participante pela interface. Comprar E1 na vitrine com final 0001. Em Meus ingressos, observar pendente e, em até 5 s, confirmado. Guardar C1.
6. Comprar E1 pela API com final 0004. Conferir 202, pending e zero vagas. Guardar ingresso T2 e código C2.
7. Antes de 30 s da compra de T2, comprar E1 pela API com final 0001 e verificar 409 sold_out. Conferir a mensagem de esgotamento na vitrine do participante.
8. Após 45 s, consultar T2 recusado e uma vaga disponível. Comprar T3 pela API com final 0001 e observar confirmação em até 5 s.
9. Tentar reduzir a lotação para um. Após a rejeição, mudar para três vagas a R$ 150 e comprar T4 pela API com final 0001. Após confirmação, o painel deve mostrar 3 confirmados, 0 pendentes, 0 check-ins, 0 vagas, R$ 350 e 0 estornados.
10. Testar C1, C1 novamente, C2 e ZZZZZZZZ. Conferir respectivamente entrada liberada, uso anterior, ingresso não confirmado e código inválido para o evento, com as mensagens exatas de F05. Verificar 1 check-in e guardar a URL.
11. Como B, verificar que a lista e a URL não revelam dados de E1. Criar e publicar E2 com uma vaga a R$ 20. Obter o ID pela API e comprar com final 0001. Guardar C3. Testar a URL de E1 como participante da seed e como visitante. Como A, verificar que C3 é inválido para E1.
12. Como A, publicar E3 com cinco vagas a R$ 50. Manter a gestão aberta. Comprar T5 pela API com final 0003 e em seguida T6 com final 0001. Guardar C6 e cancelar após confirmar T6, antes de 30 s da compra de T5.
13. Conferir ausência de E3 na vitrine e API, compra com 404 event_not_available e edição bloqueada. Em até 10 s, T6 deve estar refunded e T5 cancelled.
14. Aos 45 s da compra de T5, conferir que continua cancelled. Com C6, verificar Evento cancelado na gestão. Conferir 0 confirmados, 0 pendentes, 0 check-ins, 0 vagas, receita R$ 0 e 1 estornado.
15. Publicar E4 com cinco vagas a R$ 10. Enviar 30 compras simultâneas pela API com final 0001. Contar cinco 202 e 25 respostas 409. Em até 10 s, conferir cinco confirmados e zero vagas no painel. Repetir em E5 novo, com as mesmas condições.
16. Nas três rotas, testar ausência de chave e chave incorreta e obter 401 unauthorized. Com chave válida, comprar com cartão 123 e obter 422 invalid_request. Consultar ingresso inexistente e obter 404 ticket_not_found.
17. Executar os gates com sucesso. Derrubar o ambiente, conferir portas sem resposta e ausência de containers do projeto em docker ps. Subir de novo e autenticar as três contas.
18. Pelo README, verificar especificação, plano, contrato, relatórios, estado, instruções de agentes e PRs. Conferir a sobreposição dos commits e que o histórico de cada relatório contém somente seu commit de criação.

### Condições de entrega

Um projeto por repositório público, com o produto e os artefatos na main. O README documenta pré-requisitos, comandos de subida, parada e gates, WEB, API, contas e chave fictícias, mapa de artefatos e PRs. A subida é reproduzível com Docker e Compose por meio de `./project`. Cada microsserviço em `services/` possui Dockerfile, Compose, Makefile, entrypoint e testes próprios. O Compose geral fica em `infra/` e `./project` centraliza os comandos do ambiente integrado. As jornadas completas de QA usam Playwright em `tests/e2e/`. Explica a escolha da stack, a proteção da última vaga, o retorno assíncrono do pagamento e o isolamento da avaliação. O AGENTS.md da raiz contém comandos, regras e mapa. Entradas de outros agentes apontam para ele.

Cada contrato declara as condições de execução e mapeia cada critério da feature para ao menos um item observável. Cada aceite cruzado aparece em pelo menos um contrato. A onda paralela exige PRs distintos, mergeados e consultáveis. O primeiro commit de cada PR precisa ser anterior ao último commit do outro.

Cada tentativa de avaliação é feita por outro agente com contexto independente. Gera um novo relatório com data, commit, ferramenta, modelo, veredito e evidência por item. Depois do commit inicial, o relatório é imutável. Uma falha exige correção e outra avaliação. No fechamento, cada feature deve constar como concluída no arquivo de estado, com caminho existente para seu relatório mais recente e todos os itens aceitos. Qualquer falha nos passos 1 a 17 impede a entrega completa, mesmo com relatórios individuais favoráveis.

**Antes da primeira avaliação**, definir formato, destino e autorização específica para versionar os relatórios exigidos. As evidências usam dados fictícios e resultados sanitizados. Segredos reais e logs brutos permanecem fora do projeto. As especificações técnicas passam por revisão antes da implementação.

| ID | Condição de entrega | Verificação |
| --- | --- | --- |
| ENT-01 | Ambiente completo com um comando, seed repetível, pagamento simulado, parada e gates com testes | Passos 1, 5 e 17. |
| ENT-02 | Cada feature tem especificação, plano e contrato. Todos os critérios locais e cruzados têm verificação. | Cruzar os identificadores deste PRD com os itens dos cinco contratos. |
| ENT-03 | F04 e F05 têm trabalho simultâneo em branches distintas | Localizar ambos os PRs pelo README e confrontar as datas dos commits. |
| ENT-04 | Estado e relatórios imutáveis refletem a avaliação independente de cada revisão | Abrir o último relatório de cada feature pelo caminho do estado e conferir itens e histórico. |
| ENT-05 | A partir da main pública, outra pessoa consegue reproduzir a entrega e localizar as decisões | Rodar os 18 passos pelo README em um clone novo após os merges. |
