# NFR02 — Integridade e tempos

Applies to: F02, F03, F04, F05

## Descrição

As duas interfaces disputam a mesma lotação. Os tempos abaixo se aplicam ao simulador padrão, inclusive no ensaio final.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| NFR02-AC01 | Dois eventos independentes de cinco vagas | Em cada rajada de 30 compras há cinco aceites e 25 conflitos. Em até 10 s há cinco confirmados e nenhuma vaga. | Disparar requisições simultâneas com cartão de aprovação rápida e contar por evento. |
| NFR02-AC02 | Dois canais disputam a última vaga | Somente um ingresso ocupa a vaga | Disparar compras concorrentes e confrontar histórico, respostas e disponibilidade. |
| NFR02-AC03 | Grupos do simulador | 0001 aprova e 0002 recusa em 2–5 s. 0003 aprova e 0004 recusa em 30–40 s. Demais finais recusam em 2–5 s. | Medir desde o envio ao simulador até sua resposta e registrar o primeiro estado observado na compra. |
| NFR02-AC04 | Cancelamento com pagamento em curso | Em até 10 s confirmados estão estornados e pendentes cancelados. O retorno tardio não altera os estados. | Observar os ingressos no cancelamento e após 45 s da compra lenta. |

## Método de medição

Registrar os horários das compras, dos retornos e das consultas, junto com os totais por evento. Usar eventos novos a cada ensaio de carga. Um teste com atraso reduzido não mede o tempo do ambiente padrão.
