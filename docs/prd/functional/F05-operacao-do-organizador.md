# F05 — Operação do organizador

Domínio: Gestão | Onda: 4 | Prioridade: 1

Requisitos não funcionais relacionados: NFR02, NFR03

## Descrição

Na portaria, a pessoa responsável precisa decidir se libera a entrada. Na gestão, precisa saber quanto vendeu e acompanhar o efeito de um cancelamento.

## Capacidades

- Depende de: F01 identifica o dono. F02 fornece a página e o estado do evento. F03 fornece ocupação, preços pagos, estados dos ingressos e registro de entrada.
- Fornece: Decisão de check-in, cancelamento definitivo e seis indicadores reconciliados entre os canais.

## Comportamento esperado

- **Dado** um ingresso confirmado no evento do dono
- **Quando** ele informa o código duas vezes
- **Então** somente a primeira leitura libera entrada.

- **Dado** um ingresso confirmado e outro pendente
- **Quando** o dono cancela o evento
- **Então** as vendas fecham e a gestão passa a mostrar os efeitos do cancelamento.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| F05-AC01 | Check-in (R10) | Aplicar a primeira condição verdadeira na ordem: código inexistente ou de outro evento → `Ingresso inválido para este evento`. Evento cancelado → `Evento cancelado`. Ingresso não confirmado → `Ingresso não confirmado`. Entrada já registrada → `Ingresso já utilizado`. Caso restante → `Entrada liberada`. | Testar cada caso e repetir entrada válida. Em evento cancelado a mensagem também pode substituir o campo. |
| F05-AC02 | Cancelar evento publicado (R02, R05, R11) | Cancelamento irreversível remove o evento da vitrine e da listagem da API, impede venda, edição e republicação. Pendentes cancelam e confirmados estornam em até 10 s. | Testar as operações depois do cancelamento e consultar novamente após a resposta tardia. |
| F05-AC03 | Painel (R03, R05, R12) | Somar vendas dos dois canais. Confirmados incluem quem entrou. Pendentes contam compras em espera. Check-ins contam confirmados que entraram. Vagas seguem R05. Receita soma preços históricos dos confirmados. Estornados contam ingressos estornados. | Conferir os seis números antes e depois de check-in e cancelamento. |
| F05-AC04 | Separação de acesso (R13) | Somente o organizador dono vê dados e opera o evento, mesmo por URL direta. | Repetir leitura e escrita como organizador B, participante e visitante. Confirmar ausência do nome, indicadores e ingressos e conferir dados com A. |
| F05-AC05 | Endereço de gestão (R04) | Uma página própria reúne edição, publicação, cancelamento, check-in e painel do evento. | Guardar a URL e verificar cada operação em seu estado aplicável. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F05-SEC01 | Autorização (R13) | Toda ação de gestão verifica o titular do evento | Repetir ação direta com conta sem permissão e conferir que o painel do dono conserva o estado. |

## Fora do escopo

Leitor físico de ingressos, gestão de vários eventos em um painel e reabertura após cancelamento.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Código inválido ou já usado | A mensagem prevista evidencia o motivo | Quantidade de check-ins permanece a mesma. |
| Operação sem permissão | Sem acesso ao conteúdo do evento | Dono pode conferir que a operação não foi aplicada. |
