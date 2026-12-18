# Contrato de verificação — F04 — API de parceiros

## Pré-requisitos

Preparar um clone isolado na revisão avaliada e subir com `./project up`. Usar contas, chave, cartões e eventos fictícios com início no mês seguinte. Usar um banco exclusivo por execução, criar eventos distintos por caso, anotar revisão, horários monotônicos e resultados sanitizados. Recarregar as páginas nas medições. Concluir com `./project gates`, `./project down`, inspeção das portas e containers e nova subida para conferir a seed. Para limpar, descartar apenas o ambiente de teste dedicado. A medição dos prazos usa o simulador padrão. HTTP real na branch para as três rotas; navegador para a vitrine; serviços de F03 para preparar cancelamento e conferir métricas enquanto F05 está em paralelo. Nos itens de carga da branch, contar as aceitações e os conflitos do serviço compartilhado quando a interface irmã ainda estiver em construção. Na main repetir pelas interfaces públicas e arquivar status HTTP e indicadores da gestão.

## Itens

- **API-PARCEIROS-01** (P0D, cobre F04-AC01) — Enviar sem chave e com chave errada em cada rota, inclusive POST com JSON truncado e IDs inválidos -> Todas as respostas são 401 com o único campo error igual a unauthorized. Modo: compare status e JSON e confirme que nenhuma venda foi iniciada.
- **API-PARCEIROS-02** (P0D, cobre F04-AC02) — X04: criar rascunho a R$ 100 e duas vagas, publicar, esgotar e cancelar -> IDs das duas listagens coincidem. A API só inclui publicados, mostra 10000 centavos, horário correto e vagas 2 e 0 antes de ocultar o cancelado. Modo: compare vitrine e array autenticado a cada transição; na branch cancele via F03.
- **API-PARCEIROS-03** (P0D, cobre F04-AC03) — X05: testar JSON malformado e campos inválidos em evento indisponível ou esgotado, corpo válido em rascunho, inexistente, cancelado e esgotado, depois comprar em evento elegível -> 422 invalid_request precede 404 event_not_available e 409 sold_out. Somente a compra válida cria ingresso, devolve 202 com ticketId, code e pending e reduz a vaga da vitrine. Modo: compare corpo exato, tempo de aceite, ingressos e ocupação antes e depois de cada chamada.
- **API-PARCEIROS-04** (P0D, cobre F04-AC04) — X05: consultar compras web e parceira nos cinco estados e ID desconhecido -> Campos ticketId, code, eventId, status e checkedIn correspondem ao ingresso; falta do recurso dá 404 ticket_not_found. O booleano distingue uma entrada registrada de um ingresso apenas confirmado. Modo: obtenha IDs de fixtures ou pelas interfaces e compare os tipos e campos, inclusive após estorno.
- **E2E-PARCEIROS-05** (P0D, cobre F04-AC05) — X05: repetir a rajada de 30 compras de final 0001 em dois eventos novos de cinco vagas -> Em cada evento há cinco 202 e 25 respostas 409 sold_out, cinco confirmados e zero vagas em até 10 s. Modo: na branch ler projeção comum de F03; em main repetir X09 e conferir o painel web.
- **E2E-PARCEIROS-06** (P0D, cobre F04-SEC01) — Enviar chave e cartão de teste reconhecíveis em sucesso e em erros -> Respostas e registros de diagnóstico omitem ambos os valores. Modo: pesquise marcadores sintéticos no material local e retenha apenas contagens.
- **E2E-PARCEIROS-07** (P0D, cobre NFR02-AC01) — Disparar simultaneamente 30 compras rápidas contra cada um de dois eventos novos com cinco vagas -> Cada rodada produz cinco aceites, 25 conflitos e, em até 10 s, cinco confirmados e zero vagas. Modo: cronometre as duas rodadas e conte separadamente as respostas e os totais.
- **E2E-PARCEIROS-08** (P0D, cobre NFR02-AC02) — Alinhar em uma barreira duas compras de canais distintos para uma única vaga -> Apenas um ingresso ocupa a vaga, e ambas as leituras indicam zero vagas. Modo: compare registros do domínio, respostas das duas compras e vitrine.
- **E2E-PARCEIROS-09** (P0D, cobre NFR02-AC03) — Comprar com os finais 0001, 0002, 0003, 0004 e um final diferente -> Resposta inicial pendente. Desde o envio ao simulador, 0001 aprova e 0002 recusa em 2–5 s, 0003 aprova e 0004 recusa em 30–40 s, demais recusam em 2–5 s. Modo: registre envio e retorno do simulador por identificador sintético, sem gravar cartão.
- **E2E-PARCEIROS-10** (P0D, cobre NFR02-AC04) — Cancelar com uma compra rápida confirmada e uma aprovação lenta pendente antes de 30 s -> Em até 10 s a rápida está estornada e a lenta cancelada. Aos 45 s desde a compra lenta os estados se conservam. Modo: consulte repetidamente e registre os estados com horários relativos.
- **E2E-PARCEIROS-11** (P0D, cobre NFR03-AC01) — Inspecionar configuração padrão, seed e README -> A distribuição contém apenas contas sintéticas e chave de demonstração. Modo: confira as origens das credenciais sem reproduzir seus valores.
- **E2E-PARCEIROS-12** (P0D, cobre NFR03-AC02) — Inspecionar cadastro, compra e projeções nos dois canais -> Cadastro solicita nome, e-mail e senha. Compra de parceiro recebe buyerEmail e cardNumber. Respostas contêm somente os campos previstos. Modo: compare os nomes de campos e os tipos com a seção de interfaces e o contrato de identidade.
- **E2E-PARCEIROS-13** (P0D, cobre NFR03-AC03) — Exercitar aprovação, recusa e corpo malformado com números sintéticos reconhecíveis -> Zero ocorrências do cartão integral em resposta, histórico, banco, filas e diagnósticos. Modo: faça a busca no ambiente isolado e guarde apenas contagens por superfície.
- **E2E-PARCEIROS-14** (P0D, cobre NFR03-AC04) — Revisar a seleção de arquivos e os resultados destinados à avaliação -> A seleção contém resultados sanitizados e nenhuma credencial real ou log bruto. Modo: inspecione o conjunto final e registre somente nomes de verificações e contagens.

**X09 — verificação obrigatória em main após os dois merges.** Em clone limpo, comprar pela API com aprovação rápida e lenta no mesmo evento, registrar entrada do confirmado na gestão e ler checkedIn true pela API. Conferir os seis números, cancelar antes de 30 s da compra lenta, verificar refunded e cancelled em até 10 s, ausência em ambos os catálogos e venda bloqueada. Aos 45 s, conferir os estados preservados, checkedIn histórico do estornado e painel (0 confirmados, 0 pendentes, 0 check-ins, 0 vagas, R$ 0, 1 estornado). Em dois outros eventos, repetir as rajadas e ler cinco confirmados e zero vagas em cada painel em até 10 s. A implementação paralela usa os contratos de F01–F03. A conferência conjunta nas duas interfaces exige ambas as branches integradas.

## Cobertura

| Critério | Item P0D | Evidência a coletar |
| --- | --- | --- |
| F04-AC01 | API-PARCEIROS-01 | Compare status e JSON e confirme que nenhuma venda foi iniciada. |
| F04-AC02 | API-PARCEIROS-02 | Compare vitrine e array autenticado a cada transição; na branch cancele via F03. |
| F04-AC03 | API-PARCEIROS-03 | Compare corpo exato, tempo de aceite, ingressos e ocupação antes e depois de cada chamada. |
| F04-AC04 | API-PARCEIROS-04 | Obtenha IDs de fixtures ou pelas interfaces e compare os tipos e campos, inclusive após estorno. |
| F04-AC05 | E2E-PARCEIROS-05 | Na branch ler projeção comum de F03; em main repetir X09 e conferir o painel web. |
| F04-SEC01 | E2E-PARCEIROS-06 | Pesquise marcadores sintéticos no material local e retenha apenas contagens. |
| NFR02-AC01 | E2E-PARCEIROS-07 | Cronometre as duas rodadas e conte separadamente as respostas e os totais. |
| NFR02-AC02 | E2E-PARCEIROS-08 | Compare registros do domínio, respostas das duas compras e vitrine. |
| NFR02-AC03 | E2E-PARCEIROS-09 | Registre envio e retorno do simulador por identificador sintético, sem gravar cartão. |
| NFR02-AC04 | E2E-PARCEIROS-10 | Consulte repetidamente e registre os estados com horários relativos. |
| NFR03-AC01 | E2E-PARCEIROS-11 | Confira as origens das credenciais sem reproduzir seus valores. |
| NFR03-AC02 | E2E-PARCEIROS-12 | Compare os nomes de campos e os tipos com a seção de interfaces e o contrato de identidade. |
| NFR03-AC03 | E2E-PARCEIROS-13 | Faça a busca no ambiente isolado e guarde apenas contagens por superfície. |
| NFR03-AC04 | E2E-PARCEIROS-14 | Inspecione o conjunto final e registre somente nomes de verificações e contagens. |

14 critérios com verificação P0D. O aceite final inclui X09 no ambiente composto.
