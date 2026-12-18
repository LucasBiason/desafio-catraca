# F03 — Vagas, compras e ingressos

Domínio: Vendas | Onda: 3 | Prioridade: 1

Requisitos não funcionais relacionados: NFR02, NFR03

## Descrição

A última vaga pode ser disputada por canais diferentes. A decisão de venda precisa ser observável antes de o pagamento terminar, sem ultrapassar a lotação. A vitrine permite escolher o evento antes de autenticar. O participante conclui a compra no detalhe do evento após autenticar. O Backend controla eventos, ingressos e vagas. O Agente simula pagamentos em um serviço separado e devolve o resultado ao Backend por um contrato interno.

## Capacidades

- Depende de: F01 identifica o participante. F02 fornece elegibilidade, lotação e preço do evento.
- Fornece: Compra unitária, código único, preço histórico, disponibilidade, estado do ingresso e informação separada de entrada para F04 e F05.

## Comportamento esperado

- **Dado** uma vaga livre
- **Quando** duas compras chegam ao mesmo tempo
- **Então** somente uma ocupa a vaga.

- **Dado** um pagamento pendente em evento cancelado
- **Quando** o simulador responde depois do cancelamento
- **Então** o ingresso permanece cancelado.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| F03-AC01 | Evento elegível e dados válidos (R02, R05, R06) | Cada compra responde antes do gateway com um ingresso pendente. Pendentes + confirmados ocupam vagas. Disponibilidade é lotação menos ocupadas, ou zero se cancelado. | Comprar com cartão lento e observar a vaga antes da resposta do simulador. |
| F03-AC02 | Edição após venda (R03, R05) | Lotação abaixo da ocupação é rejeitada. Alterar o preço afeta apenas compras posteriores. | Com duas vagas ocupadas reduzir para uma. Elevar para três e conferir duas vendas de R$ 100 e uma de R$ 150. |
| F03-AC03 | Disputa pela última vaga (R07) | A ocupação nunca supera a lotação. Na vitrine aparece `Ingressos esgotados` e a API devolve `sold_out` quando esgota. | Antes de F04, disputar uma vaga pelo contrato compartilhado e conferir o total. Após integração, repetir na vitrine e na API e reconciliar ingressos e disponibilidade. |
| F03-AC04 | Pagamento simulado (R06, R08) | Exigir 16 dígitos antes de criar ingresso. Finais 0001 e 0002 aprovam e recusam respectivamente em 2–5 s. Finais 0003 e 0004 aprovam e recusam em 30–40 s. Demais finais recusam em 2–5 s. Aprovação mantém ocupação e recusa libera uma vaga. | Cronometrar os cinco grupos e testar cartão inválido sem nova reserva. |
| F03-AC05 | Histórico pessoal (R09) | Meus ingressos mostra evento, código único e estado de cada compra do participante. | Comparar duas contas e consultar ingressos antes e depois do pagamento. |
| F03-AC06 | Cancelamento (R05, R11) | Em até 10 s, confirmado passa a estornado e pendente a cancelado. Retorno tardio preserva ambos. Disponibilidade zero. | Cancelar com uma aprovação lenta em curso e conferir de novo 45 s após a compra. |
| F03-AC07 | Jornada de compra web pelo evento | O visitante escolhe uma oferta pública, entra ou cria uma conta e entra, retorna ao mesmo evento e compra como participante com vaga. A compra concluída abre Meus ingressos. Visitante e organizador não conseguem comprar. | Exercitar duas ofertas, login direto e cadastro seguido de login, verificar o evento do ingresso e confrontar tentativas de compra sem sessão ou com papel de organizador. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F03-SEC01 | Privacidade (R09) | Histórico pessoal não revela compras de outra conta. Compra de parceiro não se vincula a conta por coincidência de e-mail. | Comprar nos dois canais com o mesmo e-mail e consultar o histórico pessoal. |
| F03-SEC02 | Dados de pagamento | O número integral do cartão não aparece nas respostas, nos logs nem na persistência. | Comprar com cartão fictício rastreável e procurar o número integral nas três superfícies. |

## Fora do escopo

Compra em lote, transferência, cancelamento pelo comprador e cobrança real.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Evento indisponível ou esgotado | Venda recusada sem criar ingresso | Reconsultar o catálogo. |
| Cartão recusado | Ingresso recusado e vaga liberada | Uma nova compra depende da disponibilidade. |
