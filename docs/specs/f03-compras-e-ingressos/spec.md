---
spec_template: 1
feature: F03
ceremony: full
prd_source: docs/prd/functional/F03-compras-e-ingressos.md
---

# F03 — Vagas, compras e ingressos

## 1. Visão técnica

Uma compra reserva exatamente uma vaga e emite um ingresso antes do resultado do pagamento simulado. A origem é a sessão de participante fornecida por F01 ou o parceiro autenticado por F04. F02 fornece o evento e a titularidade. As regras R02, R03 e R05–R09 regem elegibilidade, lotação, histórico e pagamento. R11 fecha vendas e impede reativação após o cancelamento. R10 e R12 recebem dados de vendas na operação do organizador em F05.

A fundação define FastAPI e o frontend React como serviços separados. As interfaces de vendas abaixo são propostas de implementação para validação. O PRD determina resultados e janelas de tempo. A coordenação das quatro features propõe o mecanismo transacional e a composição do simulador.

## 2. Impacto arquitetural

```mermaid
flowchart LR
    WEB[SPA React] -->|API de compra| HTTP[Backend FastAPI]
    API[Parceiro via F04] -->|API parceira| HTTP
    G[Gestão via F05] -->|API de gestão| HTTP
    HTTP -->|Persiste e aplica transições| P[("Eventos, ingressos e trabalhos")]
    W[Agente de pagamentos] -->|"Consulta trabalhos e envia resultados pela rede privada"| HTTP
```

Web e API chamam a mesma operação. O detalhamento da oferta ocorre na rota SPA de F02 após autenticação e retorno de F01. O frontend apresenta o formulário de compra somente ao participante quando houver vaga. O recebimento de um pedido web passa pela autenticação de F01 e proteção antifalsificação antes da validação de domínio. O comprador web vem da sessão. Um titular enviado no formulário não participa da decisão. O e-mail do parceiro nunca identifica o titular de uma conta. Consultar histórico sempre filtra por identidade e origem. F03-SEC01 confronta compras com e-mail coincidente. Para a gestão, exigir o organizador dono em toda operação, inclusive após obter o bloqueio da linha.

O número de cartão atravessa somente a fronteira de entrada do Backend. Validar a cadeia de 16 caracteres ASCII numéricos, derivar o perfil e o vencimento em memória e descartar a cadeia. Consultas usam parâmetros ORM. O serializer limita campos e o tratamento de erros suprime valores de entrada, inclusive Pydantic. Não registrar payload, e-mail, código de ingresso ou credenciais em diagnósticos. Testar as três superfícies de vazamento em F03-SEC02.

## 3. Decisões técnicas

- **Serialização por evento.** No PostgreSQL 16, transação curta em READ COMMITTED bloqueia a linha do evento por ID antes de qualquer ingresso. Depois do lock relê elegibilidade, lotação, preço, ocupação e, quando necessário, identidade do dono. Reservar, editar capacidade/preço, cancelar, registrar entrada e aplicar retorno seguem a mesma ordem. A contagem é feita em uma instrução posterior ao lock para enxergar o último commit. Eventos distintos podem avançar independentemente. Candidata a ADR, motivada por R03/R07/R11.
- **Reserva e processamento duráveis.** Uma transação do Backend cria o ingresso pendente e o trabalho com identificador exclusivo, perfil de simulação e vencimento. O recibo pendente sai após commit. O Agente consulta trabalhos devidos por HTTP privado, calcula o resultado de forma determinística e devolve a decisão pelo mesmo contrato. Um trabalho permanece disponível até aplicação ou cancelamento. A entrega pode se repetir após falha de comunicação.
- **Aplicação do resultado.** O Backend identifica evento e ingresso pelo trabalho e bloqueia evento, ingresso e trabalho nessa ordem. Revalida elegibilidade do evento, ingresso pendente, vencimento e trabalho aplicável na mesma transação. Confere se o resultado é compatível com o perfil gravado. Aplica a transição e registra a resolução do trabalho juntos. Reentrega idêntica e retorno após cancelamento recebem confirmação sem alterar dados. Resultado incompatível com o perfil ou com uma aplicação anterior recebe 409. A repetição de uma falha anterior ao commit preserva trabalho e estado.
- **Relógio.** Configuração proposta de 3 s ou 35 s desde a submissão e consulta a cada 250 ms. O Backend disponibiliza trabalhos no vencimento e ordena do mais antigo para o mais recente. Registrar em UTC o instante de transição para aferição. Após reinício do Agente, o Backend volta a oferecer os trabalhos devidos. Aferir as janelas de R08/NFR02 com o serviço padrão disponível.
- **Falha na reserva.** Rollback abrange ingresso, ocupação decorrente e agendamento. Gerar código aleatório com restrição única, usar savepoint para colisão e nova tentativa limitada. Falha definitiva retorna erro operacional sem confirmação de compra. Perda da resposta após commit tem resultado incerto para o cliente. Não repetir automaticamente POST de compra, pois uma nova submissão é outra venda.
- **Composição proposta.** O backend em Python 3.13, FastAPI, SQLAlchemy 2 síncrono, psycopg 3 e Alembic fornece a API consumida pelo frontend React. A onda de F03 acrescenta o serviço `agent`, com imagem e processo próprios, sem porta publicada, em rede privada com o Backend. O Agente recebe configuração de comunicação interna e dispensa credenciais de banco e acesso a modelos de linguagem. O `up` inclui esse serviço a partir de F03. A [arquitetura](../../design/architecture.md) registra a divisão de responsabilidades.

## 4. Visão de componentes

Em `services/backend/catraca/sales/`, `routers/purchase.py` e `routers/history.py` recebem dados e identidade e devolvem projeções da API. O frontend em `services/frontend/` compõe a vitrine e Meus ingressos. `controllers/purchase.py` coordena a compra para ambas as origens. `controllers/history.py` solicita a consulta restrita ao participante. `validators/purchase.py` verifica campos, papel e elegibilidade via repositório dentro da unidade de trabalho. `schemas/purchase.py` distingue compra pessoal e compra por parceiro. `repositories/tickets.py` controla transação, locks, agregação e gravação por ORM. `models/ticket.py` descreve a linha persistida. `serializers/ticket.py` monta explicitamente o recibo e a consulta.

O Backend expõe o adaptador HTTP privado de consulta e aplicação de resultados e encapsula as transações de vendas. O Agente organiza suas ações em cliente do contrato interno, processamento da política de simulação e envio de resultado. O processo de inicialização do Agente compõe esses componentes. A consulta de disponibilidade e métricas produz uma fotografia única de evento e agregados por instrução. A edição em F02 chama a guarda de ocupação na própria unidade de trabalho. A gestão em F05 fornece a política de decisão de check-in, aplicada dentro do bloqueio de F03. Uma falha de persistência interrompe o caso de uso e desfaz as alterações da transação. A saúde existente permanece na composição da aplicação.

## 5. Contratos de interface

| Operação proposta | Entrada e autorização | Resultado observável |
| --- | --- | --- |
| Compra pelo detalhe `POST /api/events/{event_id}/purchases` | Sessão de participante, formulário com cartão e token antifalsificação válido. O ID é o do evento aberto. | Após commit, 202 com recibo pendente e navegação da SPA para Meus ingressos em `/me/tickets`. Sessão ausente ou inválida recebe 401. Organizador recebe 403. Formulário inválido recebe 422 sem eco. Evento indisponível recebe 404. Esgotamento recebe 409 com `Ingressos esgotados`. |
| `GET /api/me/tickets` | Participante autenticado, sem seletor de comprador | 200 com evento, código e estado de cada ingresso pessoal para exibição em `/me/tickets`. Sessão ausente recebe 401 na API e abre o login na SPA. |
| `buy(event_id,buyer,card)` | Comprador pessoal derivado de Principal ou comprador de parceiro com e-mail validado. Validar dados antes de consultar disponibilidade | Recibo ticketId, code e status pending. Erros ordenados invalid_request, event_not_available, sold_out. F04 autentica antes desses passos e traduz para 422/404/409 ou 202. |
| `availability(event_id)` e guarda de edição | Catálogo de F02/F04, edição pelo dono segundo F02 | Disponíveis = capacidade − quantidade em pending ou confirmed. Cancelado tem zero. Edição rejeita nova lotação menor que ocupação na mesma transação. |
| `get_ticket(id)` | F04 após autenticar parceiro | ticketId, code, eventId e status como strings, checkedIn booleano. Inexistente retorna ticket_not_found. A consulta admite ambos os canais. |
| `check_in(event_id,code,actor)` | Organizador dono. Procurar código limitado ao evento, aplicar decisão R10 de F05 sob lock | Um único registro de entrada. A política ordena código inválido/estrangeiro, evento cancelado, ingresso não confirmado, já utilizado, liberação. F05 apresenta a mensagem exata. |
| `cancel_event(event_id,actor)` | Organizador dono do evento publicado | Em uma transação marca evento cancelled, transforma pending em cancelled e confirmed em refunded. Repetir em cancelado conserva o estado. |
| `GET /internal/payments/jobs` | Identidade do serviço Agente | 200 com lote de trabalhos devidos, em ordem de vencimento e ID. Cada item contém `jobId` UUID, `profile` de simulação e `dueAt` em UTC. Lote vazio usa `[]`. |
| `POST /internal/payments/jobs/{job_id}/result` | Identidade do serviço Agente, `job_id` UUID e corpo JSON com `outcome` | 204 ao aplicar, repetir resultado idêntico ou receber resultado de trabalho cancelado. Trabalho desconhecido 404, tipo inválido 422, vencimento futuro ou resultado incompatível com o perfil ou com a aplicação anterior 409. |
| `apply_payment(job_id,outcome)` | Caso de uso interno do Backend | Sob bloqueio, processa somente trabalho devido associado a ingresso pending e evento elegível. A unidade de trabalho aplica no máximo uma transição por trabalho. |
| `event_metrics(event_id,actor)` | Organizador dono via F05 | Total confirmado, pendente, check-ins em confirmados, vagas, soma de preços confirmados e estornados dos dois canais. Uma consulta consistente serve o painel. |

A seleção pública abre o detalhe autenticado em `/events/:eventId`. Para visitante, F01 preserva esse endereço durante cadastro e login. Para participante autenticado, o formulário usa somente o ID do evento aberto e mantém o contrato de compra existente. Organizador pode consultar o detalhe, sem ter acesso ao formulário de compra. A elegibilidade e a autorização são reavaliadas no Backend a cada tentativa, inclusive em chamadas diretas e quando a última vaga desaparece após abrir a página. Não há compra automática após login.

As operações `/internal/payments/` exigem autenticação de serviço na rede privada. Retornam 401 para chamada sem credencial válida e ficam fora do proxy publicado. O Agente repete entrega incerta com o mesmo `jobId` e resultado. A consulta e o retorno dispensam identificadores de evento, ingresso ou comprador, cartão e final do cartão.

Os perfis contratuais são `fast_accept`, `fast_decline`, `slow_accept` e `slow_decline`. O Backend converte em memória os cinco grupos de R08 nesses quatro perfis, agrupando as outras terminações na recusa rápida. O resultado do Agente é `approved` ou `declined`. Por exemplo, um trabalho `slow_accept` recebe `{"outcome":"approved"}` a partir de seu vencimento.

## 6. Modelo de dados

Ingresso tem ID UUID exposto como string, código aleatório único, FK de evento, canal, FK de participante opcional, e-mail de parceiro opcional, preço histórico em centavos positivos, status, instante de criação, instante de transição e checked_in_at opcional. Persistir horários com fuso e apresentar a hora convertida quando necessário. Restrição por canal exige participante apenas em compras pessoais, e-mail apenas em compras de parceiro. O cartão e seu final ficam fora do modelo. Índices de evento/status e participante sustentam ocupação e histórico. A edição preserva o preço do ingresso.

O Backend persiste um trabalho por compra, com ID, FK única do ingresso, perfil categórico, `due_at`, estado e resultado aplicado opcional. Índice de estado e vencimento sustenta a consulta de trabalhos devidos. Cancelamento conclui trabalhos de pagamentos pendentes na mesma transação que altera evento e ingressos.

Estados iniciais e finais são pending (pendente), confirmed (confirmado), declined (recusado), cancelled (cancelado) e refunded (estornado). Aprovação transforma pending em confirmed. Recusa transforma pending em declined. Cancelamento de evento transforma pending em cancelled e confirmed em refunded e preserva declined. Ingresso só ganha checked_in_at quando está confirmado. O registro histórico permanece após estorno. A API projeta checkedIn a partir desse registro e o painel conta apenas entradas de confirmados. Preservar ingressos e vínculos ao cancelar um evento.

## 7. Estratégia de testes

Usar pytest com testes de política e transição, integração com PostgreSQL real e ensaios nos canais. Manter casos em `services/backend/tests/sales/` e os cruzados junto à integração. Inicializar com `./project up`, verificar com `./project gates` e encerrar com `./project down`. Testes temporais usam o Agente via rede privada e o Backend padrão. Nas disputas usar conexões de banco e sessões HTTP independentes e uma barreira inicial. Uma transação aberta pelo teste não pode ocultar os dados das conexões concorrentes. Todos os resultados abaixo são esperados.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F03-AC01 | X03. Tentar comprar em rascunho, publicar duas vagas e comprar com final 0003. Recarregar antes de 30 s. | Rascunho recusa sem ingresso. Compra publica exatamente um ingresso pendente antes do retorno e deixa uma vaga livre. |
| F03-AC02 | X03/X08. Ocupar duas vagas a 10000 centavos, tentar reduzir para uma, aumentar para três a 15000 e vender novamente. Confirmar as três. | Redução falha sem alterar lotação nem preço. Os valores individuais são 10000, 10000 e 15000 e a soma resulta em 35000 centavos. |
| F03-AC03 | Sincronizar dois compradores na última vaga com barreira e conexões distintas. Repetir após integração com um pedido web e outro de parceiro nos dois sentidos. | Somente uma compra persiste. A vitrine esgotada mostra `Ingressos esgotados` e nova tentativa autenticada na API recebe 409 sold_out. |
| F03-AC04 | Enviar cartão curto, longo e com letras. Num evento livre comprar com finais 0001, 0002, 0003, 0004 e 9876 e observar o primeiro e o último estado. | Inválidos preservam vagas. Toda compra válida começa pending. A ordem final é confirmed, declined, confirmed, declined, declined. Somente os dois confirmados ocupam vagas. |
| F03-AC05 | X02. Cadastrar e autenticar duas pessoas, comprar em ambas, reabrir Meus ingressos antes e depois do pagamento e após sair. | Cada conta vê apenas seu evento, código distinto e estado atualizado. Sem sessão o histórico fica inacessível. |
| F03-AC06 | X08. Criar um confirmado e um pendente de aprovação lenta, cancelar pelo dono antes de 30 s, repetir o cancelamento e reconsultar aos 45 s. | Em até 10 s o confirmado está refunded e o pendente cancelled. Disponibilidade zero. Repetição e retorno tardio conservam estados e totais. |
| F03-AC07 | No navegador, selecionar um evento na vitrine como visitante. Autenticar uma conta existente, voltar ao evento e comprar. Repetir com evento distinto e conta recém-cadastrada. Confrontar organizador, visitante, evento esgotado e acesso direto à API | As duas compras referem-se ao evento escolhido e abrem Meus ingressos. Cadastro exige login. Organizador e visitante não criam compras. A página esgotada não oferece compra, e o Backend mantém suas guardas |
| F03-SEC01 | Usar o e-mail de um participante em uma compra de parceiro e em outra compra pessoal. Tentar selecionar o histórico de terceiro por parâmetros. | A conta mostra somente a compra pessoal. A compra por parceiro mantém titular de conta nulo e a escolha de titular pelo cliente não produz efeito. |
| F03-SEC02 | Exercitar aprovações, recusas e erros com sequências fictícias identificáveis. Procurá-las em HTML, JSON, histórico, tabelas persistidas, metadados do trabalho e logs do Backend, Agente e banco. | Nenhum número integral é encontrado. Registrar somente o total de ocorrências por superfície. |
| NFR02-AC01 | X05/X09. Em dois eventos novos com cinco vagas disparar 30 compras simultâneas por evento com final 0001. Antes de F04 usar conexões independentes no serviço. Após o merge usar API real e painel. | Cada rodada aceita cinco e rejeita 25 por esgotamento. Na API são cinco 202 e 25 respostas 409. Em até 10 s o painel de cada evento tem cinco confirmados e zero vagas. |
| NFR02-AC02 | X05. Partir de uma vaga e iniciar juntos uma compra pelo participante e uma pelo parceiro. Consultar o ingresso vencedor e reler a vitrine. | A soma de pendentes e confirmados é um. Ambos os canais mostram zero vagas e a consulta do vencedor corresponde ao código emitido. |
| NFR02-AC03 | Medir a submissão e a transição registrada pelo Backend com o Agente ativo no ambiente padrão para os cinco grupos, observando o estado por consultas periódicas e registrando instantes UTC. | 0001 confirma e 0002 recusa em 2–5 s. 0003 confirma e 0004 recusa em 30–40 s. Outro final recusa em 2–5 s. |
| NFR02-AC04 | Cancelar com um confirmado e um pendente lento e consultar até 10 s e novamente aos 45 s da compra. Reaplicar o mesmo resultado pelo port interno. | O estornado e o cancelado conservam os estados terminais e o painel mantém zero vagas e zero receita. |
| NFR03-AC01 | Inspecionar seed, configuração distribuída, README e fixtures de compra usados desde o clone limpo. | Apenas contas e chave fictícias são distribuídas. Nenhum segredo externo é necessário para simular a venda. |
| NFR03-AC02 | Inspecionar cadastro com nome, e-mail e senha, compra web por sessão e compra de parceiro com buyerEmail e cardNumber após F04. | Cadastro coleta os três campos previstos. A resposta 202 traz somente ticketId, code e status. A consulta traz somente ticketId, code, eventId, status e checkedIn. |
| NFR03-AC03 | Usar cartões sintéticos rastreáveis em sucesso, recusa e validação inválida, inclusive com corpo malformado. Examinar respostas, histórico, armazenamento e diagnósticos. | Zero ocorrências do cartão integral, inclusive no detalhe de erro de validação. |
| NFR03-AC04 | Inspecionar a seleção final de evidências e arquivos antes de publicar. Confrontar os nomes e campos com os resultados agregados do ensaio. | Somente identificadores fictícios, estado, contagens e horários necessários aparecem. Nenhum segredo real ou log bruto é incluído. |
