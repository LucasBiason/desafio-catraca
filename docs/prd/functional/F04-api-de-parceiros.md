# F04 — API de parceiros

Domínio: Integrações | Onda: 4 | Prioridade: 1

Requisitos não funcionais relacionados: NFR02, NFR03

## Descrição

O parceiro precisa vender e verificar um ingresso a partir de seu próprio sistema. Os identificadores são strings e o contrato usa JSON.

## Capacidades

- Depende de: F02 oferece os eventos elegíveis. F03 fornece compra, vagas e consulta do ingresso.
- Fornece: Três operações autenticadas por X-Api-Key e ingressos de parceiro que entram no painel, no check-in e no cancelamento.

## Comportamento esperado

- **Dado** um evento publicado com vaga
- **Quando** o parceiro envia uma compra válida
- **Então** recebe o código e o identificador enquanto o pagamento está pendente.

- **Dado** uma requisição sem chave e com corpo inválido
- **Quando** ela chega à API
- **Então** a API responde pelo erro de autenticação primeiro.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| F04-AC01 | Qualquer uma das três rotas | Chave ausente ou incorreta produz 401 com `{"error":"unauthorized"}` | Tentar cada rota das duas maneiras, inclusive com ID e corpo inválidos. |
| F04-AC02 | GET /api/partner/events (R02, R05) | 200 com lista de publicados não cancelados, inclusive esgotados. Campos id, name, startsAt, priceCents e availableSeats. | Publicar evento de R$ 100 com duas vagas e conferir 10000 centavos e 2 disponíveis. Comparar com a vitrine. |
| F04-AC03 | POST /api/partner/events/{eventId}/purchases (R06, R07, R09) | Com buyerEmail válido e cardNumber de 16 dígitos devolve 202 com ticketId, code e status pending. Após autenticação, prioriza 422 invalid_request por corpo inválido, 404 event_not_available por evento inexistente, em rascunho ou cancelado, depois 409 sold_out. Erros usam o campo error. | Testar campos ausentes e malformados, combinar falhas e conferir que as recusas preservam vagas. |
| F04-AC04 | GET /api/partner/tickets/{ticketId} (R08, R09, R10, R11) | 200 com ticketId, code, eventId, status e checkedIn booleano em qualquer canal. ID inexistente gera 404 ticket_not_found. | Consultar compras web e parceira. Conferir pendente/pending, confirmado/confirmed, recusado/declined, cancelado/cancelled e estornado/refunded. Entrada é independente do status. |
| F04-AC05 | Duas rodadas em eventos novos de 5 vagas (R07, R12) | Cada rajada de 30 compras simultâneas produz exatamente cinco 202 e 25 respostas 409. Em até 10 s o painel mostra cinco confirmados e zero vagas. | Usar aprovação rápida, contar respostas por rodada e conferir o painel integrado. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F04-SEC01 | Chave de parceiro | Chaves e cartões ficam fora das respostas e dos registros de diagnóstico | Usar dados de teste identificáveis e conferir ausência dos valores nos diagnósticos. |

## Fora do escopo

Cadastro de parceiros, OAuth e vinculação automática a contas.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Chave recusada | 401 antes da consulta | Repetir com a chave de demonstração. |
| Ingresso ausente | 404 com error igual a ticket_not_found | Conferir o ID informado. |
