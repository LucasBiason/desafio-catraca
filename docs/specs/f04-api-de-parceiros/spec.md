---
spec_template: 1
feature: F04
ceremony: full
prd_source: docs/prd/functional/F04-api-de-parceiros.md
---

# F04 — API de parceiros

## 1. Visão técnica

As três operações JSON permitem descobrir eventos, emitir um ingresso e consultá-lo por identificador. A fundação existente oferece saúde e comandos de ambiente. A integração depende dos contratos de catálogo de F02 e de compra de F03, a integrar antes da implementação desta onda. O PRD F04 fixa os campos, a precedência e os limites de concorrência.

## 2. Impacto arquitetural

Parceiro → autenticação de prefixo → validação e adaptação HTTP → catálogo F02 ou serviço F03 → PostgreSQL. Somente o serviço de compra reserva uma vaga. A API consulta o estado no Backend, que registra a reserva e aplica os resultados enviados de forma assíncrona pelo Agente de F03. Uma resposta inválida do cliente não inicia transação de venda. O cabeçalho e o corpo são sensíveis: comparação segura da chave, projeções por lista de campos e registros limitados a operação, status e duração (F04-SEC01).

## 3. Decisões técnicas

Proposta para aprovação: adaptador no serviço de backend FastAPI em Python 3.13, acessível pelo proxy em `/api/partner/`, com acesso a PostgreSQL 16 exclusivamente pelos serviços síncronos SQLAlchemy 2/psycopg 3 da base. A chave fictícia documentada pertence à API de parceiros. O catálogo usa a mesma seleção pública da vitrine e compõe as vagas com leitura consistente. O parceiro pode consultar ingresso de qualquer canal pelo ID autorizado pela chave de demonstração. O PRD não define idempotência de compra: cada POST aceito cria um ingresso. Não repetir automaticamente um POST de resultado incerto.

## 4. Visão de componentes

Em `services/backend/catraca/partners/`, `router.py` expõe as operações e adapta os resultados do domínio. `auth.py` protege as três rotas antes de leitura do corpo ou coerção de parâmetros. `schemas.py` valida e serializa por operação. IDs chegam como strings, e o adaptador converte ID desconhecido ou malformado em ausência do recurso. `list_published()` fornece os eventos; `availability` fornece a lotação disponível. `buy(event_id,buyer,card)` usa identidade de canal parceiro, sem associação por coincidência de e-mail. `get_ticket(id)` devolve uma projeção de F03. Falhas de domínio viram os erros estáveis da seção 5.

## 5. Contratos de interface

Todas as operações exigem `X-Api-Key` e respondem em `application/json`. Uma chave ausente ou incorreta resulta sempre em 401 `{"error":"unauthorized"}`, mesmo com ID desconhecido ou JSON ilegível. Não usar a resposta automática de validação do framework com o campo detail.

| Método e caminho | Entrada | Sucesso | Falha após autenticar |
| --- | --- | --- | --- |
| GET /api/partner/events | Sem corpo | 200, array de eventos publicados, inclusive esgotados. Exemplo de elemento: `{"id":"e1","name":"Encontro","startsAt":"2027-03-01T12:00:00Z","priceCents":10000,"availableSeats":2}`. | Uma seleção vazia devolve 200 com `[]`. |
| POST /api/partner/events/{eventId}/purchases | JSON objeto com buyerEmail string de e-mail válido e cardNumber string de 16 dígitos ASCII. Preservar zeros iniciais. | 202 `{"ticketId":"t1","code":"ABCD1234","status":"pending"}` antes do resultado do pagamento. | Primeiro 422 `{"error":"invalid_request"}` para JSON inválido, tipos, formato ou campos obrigatórios. Depois 404 `{"error":"event_not_available"}` para evento inexistente, rascunho ou cancelado. Por último 409 `{"error":"sold_out"}`. |
| GET /api/partner/tickets/{ticketId} | ID string no caminho | 200 `{"ticketId":"t1","code":"ABCD1234","eventId":"e1","status":"confirmed","checkedIn":false}`. | 404 `{"error":"ticket_not_found"}` para ID ausente no domínio. |

IDs e códigos são strings opacas. startsAt é uma data/hora com fuso, valores em centavos e vagas são inteiros. status aceita pending, confirmed, declined, cancelled ou refunded. checkedIn é booleano e preserva o registro histórico de entrada, inclusive quando houver estorno.

## 6. Modelo de dados

F04 não cria tabelas nem migrações. O preço em centavos, a capacidade e o estado vêm do evento. Cada ingresso aceito tem identificador e código únicos, preço histórico e canal parceiro. A ocupação soma pendentes e confirmados. O serviço de compra adquire lock do evento antes de tocar no ingresso e confirma ou desfaz toda a transação. As recusas não ocupam vagas. O cartão passa em memória ao classificador do simulador. E-mail, chave e cartão ficam fora das projeções.

## 7. Estratégia de testes

Em `services/backend/tests/`, combinar testes de contrato, transação com conexões independentes e jornadas de navegador. HTTP real na branch para as três rotas; navegador para a vitrine; serviços de F03 para preparar cancelamento e conferir métricas enquanto F05 está em paralelo. Preparar um clone isolado na revisão avaliada e subir com `./project up`. Usar contas, chave, cartões e eventos fictícios com início no mês seguinte. Usar um banco exclusivo por execução, criar eventos distintos por caso, anotar revisão, horários monotônicos e resultados sanitizados. Recarregar as páginas nas medições. Concluir com `./project gates`, `./project down`, inspeção das portas e containers e nova subida para conferir a seed. Para limpar, descartar apenas o ambiente de teste dedicado. A medição dos prazos usa o simulador padrão.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F04-AC01 | Enviar sem chave e com chave errada em cada rota, inclusive POST com JSON truncado e IDs inválidos | Todas as respostas são 401 com o único campo error igual a unauthorized |
| F04-AC02 | X04: criar rascunho a R$ 100 e duas vagas, publicar, esgotar e cancelar | IDs das duas listagens coincidem. A API só inclui publicados, mostra 10000 centavos, horário correto e vagas 2 e 0 antes de ocultar o cancelado |
| F04-AC03 | X05: testar JSON malformado e campos inválidos em evento indisponível ou esgotado, corpo válido em rascunho, inexistente, cancelado e esgotado, depois comprar em evento elegível | 422 invalid_request precede 404 event_not_available e 409 sold_out. Somente a compra válida cria ingresso, devolve 202 com ticketId, code e pending e reduz a vaga da vitrine |
| F04-AC04 | X05: consultar compras web e parceira nos cinco estados e ID desconhecido | Campos ticketId, code, eventId, status e checkedIn correspondem ao ingresso; falta do recurso dá 404 ticket_not_found. O booleano distingue uma entrada registrada de um ingresso apenas confirmado |
| F04-AC05 | X05: repetir a rajada de 30 compras de final 0001 em dois eventos novos de cinco vagas | Em cada evento há cinco 202 e 25 respostas 409 sold_out, cinco confirmados e zero vagas em até 10 s |
| F04-SEC01 | Enviar chave e cartão de teste reconhecíveis em sucesso e em erros | Respostas e registros de diagnóstico omitem ambos os valores |
| NFR02-AC01 | Disparar simultaneamente 30 compras rápidas contra cada um de dois eventos novos com cinco vagas | Cada rodada produz cinco aceites, 25 conflitos e, em até 10 s, cinco confirmados e zero vagas |
| NFR02-AC02 | Alinhar em uma barreira duas compras de canais distintos para uma única vaga | Apenas um ingresso ocupa a vaga, e ambas as leituras indicam zero vagas |
| NFR02-AC03 | Comprar com os finais 0001, 0002, 0003, 0004 e um final diferente | Resposta inicial pendente. Desde o envio ao simulador, 0001 aprova e 0002 recusa em 2–5 s, 0003 aprova e 0004 recusa em 30–40 s, demais recusam em 2–5 s |
| NFR02-AC04 | Cancelar com uma compra rápida confirmada e uma aprovação lenta pendente antes de 30 s | Em até 10 s a rápida está estornada e a lenta cancelada. Aos 45 s desde a compra lenta os estados se conservam |
| NFR03-AC01 | Inspecionar configuração padrão, seed e README | A distribuição contém apenas contas sintéticas e chave de demonstração |
| NFR03-AC02 | Inspecionar cadastro, compra e projeções nos dois canais | Cadastro solicita nome, e-mail e senha. Compra de parceiro recebe buyerEmail e cardNumber. Respostas contêm somente os campos previstos |
| NFR03-AC03 | Exercitar aprovação, recusa e corpo malformado com números sintéticos reconhecíveis | Zero ocorrências do cartão integral em resposta, histórico, banco, filas e diagnósticos |
| NFR03-AC04 | Revisar a seleção de arquivos e os resultados destinados à avaliação | A seleção contém resultados sanitizados e nenhuma credencial real ou log bruto |
