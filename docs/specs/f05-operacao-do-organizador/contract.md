# Contrato de verificação — F05 — Operação do organizador

## Pré-requisitos

Preparar um clone isolado na revisão avaliada e subir com `./project up`. Usar contas, chave, cartões e eventos fictícios com início no mês seguinte. Usar um banco exclusivo por execução, criar eventos distintos por caso, anotar revisão, horários monotônicos e resultados sanitizados. Recarregar as páginas nas medições. Concluir com `./project gates`, `./project down`, inspeção das portas e containers e nova subida para conferir a seed. Para limpar, descartar apenas o ambiente de teste dedicado. A medição dos prazos usa o simulador padrão. Navegador real para o dono e sessões independentes para as recusas; F03 prepara compras de canal parceiro na branch, inclusive contendas e grupos do simulador. Comparações que exigem a API HTTP de F04 repetem-se em main. Nos itens de carga da branch, contar as aceitações e os conflitos do serviço compartilhado quando a interface irmã ainda estiver em construção. Na main repetir pelas interfaces públicas e arquivar status HTTP e indicadores da gestão.

## Itens

- **E2E-GESTAO-01** (P0D, cobre F05-AC01) — X08: testar código inventado e de outro evento, válido em evento cancelado, ingresso pendente ou recusado, ingresso confirmado novo e repetido. Alinhar duas primeiras leituras do mesmo código -> As cinco mensagens de R10 respeitam a precedência da seção 5. Em dupla leitura, uma única entrada é liberada e a outra informa Ingresso já utilizado. Modo: use sessões do titular, confira o texto exato e a diferença de um no contador.
- **E2E-GESTAO-02** (P0D, cobre F05-AC02) — X07/X08: cancelar publicado com um confirmado e um pendente lento e tentar vender, editar e republicar -> Evento sai do catálogo, zero vagas, edição e republicação recusadas, confirmed vira refunded e pending vira cancelled em até 10 s. Aos 45 s o retorno tardio conserva ambos. Modo: confira a vitrine, as mutações e a consulta F03; na main confira também GET e POST parceiros.
- **E2E-GESTAO-03** (P0D, cobre F05-AC03) — X08: vender duas unidades a R$ 100, editar e vender uma a R$ 150 em evento de capacidade três; registrar entrada, depois cancelar -> Na ordem confirmados, pendentes, check-ins, vagas, receita e estornados: (3,0,0,0,R$ 350,0), após entrada (3,0,1,0,R$ 350,0), após cancelar (0,0,0,0,R$ 0,3). Modo: distribua as vendas entre os canais usando F03 na branch e confira todos os valores ao recarregar.
- **E2E-GESTAO-04** (P0D, cobre F05-AC04) — X06: guardar URL de A e abrir como A, organizador B, participante e visitante. Repetir POST de cada ação com suas sessões -> Somente A lê nome, ingressos e indicadores e altera estado. Respostas de recusa omitem dados privados e A observa o estado preservado. Modo: compare GET e POST diretos, sem seguir redirecionamento inicialmente, e releia o evento com A.
- **E2E-GESTAO-05** (P0D, cobre F05-AC05) — X07: guardar a URL no rascunho e regressar após editar, publicar, conferir painel, registrar entrada e cancelar -> A mesma página concentra as cinco funções, exibe os controles aplicáveis e conserva o acesso do titular depois do cancelamento. Modo: abra a URL salva após cada ação e registre controles, estado e mensagens.
- **E2E-GESTAO-06** (P0D, cobre F05-SEC01) — Forjar POST de edição, publicação, cancelamento e check-in para evento alheio; com A repetir sem token CSRF -> Recusa sem exposição e sem mudança de evento ou ingresso. Token CSRF inválido produz 403. Modo: use um caso em estado aplicável por mutação, compare o snapshot do dono antes e depois.
- **E2E-GESTAO-07** (P0D, cobre NFR02-AC01) — Disparar simultaneamente 30 compras rápidas contra cada um de dois eventos novos com cinco vagas -> Cada rodada produz cinco aceites, 25 conflitos e, em até 10 s, cinco confirmados e zero vagas. Modo: cronometre as duas rodadas e conte separadamente as respostas e os totais.
- **E2E-GESTAO-08** (P0D, cobre NFR02-AC02) — Alinhar em uma barreira duas compras de canais distintos para uma única vaga -> Apenas um ingresso ocupa a vaga, e ambas as leituras indicam zero vagas. Modo: compare registros do domínio, respostas das duas compras e vitrine.
- **E2E-GESTAO-09** (P0D, cobre NFR02-AC03) — Comprar com os finais 0001, 0002, 0003, 0004 e um final diferente -> Resposta inicial pendente. Desde o envio ao simulador, 0001 aprova e 0002 recusa em 2–5 s, 0003 aprova e 0004 recusa em 30–40 s, demais recusam em 2–5 s. Modo: registre envio e retorno do simulador por identificador sintético, sem gravar cartão.
- **E2E-GESTAO-10** (P0D, cobre NFR02-AC04) — Cancelar com uma compra rápida confirmada e uma aprovação lenta pendente antes de 30 s -> Em até 10 s a rápida está estornada e a lenta cancelada. Aos 45 s desde a compra lenta os estados se conservam. Modo: consulte repetidamente e registre os estados com horários relativos.
- **E2E-GESTAO-11** (P0D, cobre NFR03-AC01) — Inspecionar configuração padrão, seed e README -> A distribuição contém apenas contas sintéticas e chave de demonstração. Modo: confira as origens das credenciais sem reproduzir seus valores.
- **E2E-GESTAO-12** (P0D, cobre NFR03-AC02) — Inspecionar cadastro, compra e projeções nos dois canais -> Cadastro solicita nome, e-mail e senha. Compra de parceiro recebe buyerEmail e cardNumber. Respostas contêm somente os campos previstos. Modo: compare os nomes de campos e os tipos com a seção de interfaces e o contrato de identidade.
- **E2E-GESTAO-13** (P0D, cobre NFR03-AC03) — Exercitar aprovação, recusa e corpo malformado com números sintéticos reconhecíveis -> Zero ocorrências do cartão integral em resposta, histórico, banco, filas e diagnósticos. Modo: faça a busca no ambiente isolado e guarde apenas contagens por superfície.
- **E2E-GESTAO-14** (P0D, cobre NFR03-AC04) — Revisar a seleção de arquivos e os resultados destinados à avaliação -> A seleção contém resultados sanitizados e nenhuma credencial real ou log bruto. Modo: inspecione o conjunto final e registre somente nomes de verificações e contagens.

**X09 — verificação obrigatória em main após os dois merges.** Em clone limpo, comprar pela API com aprovação rápida e lenta no mesmo evento, registrar entrada do confirmado na gestão e ler checkedIn true pela API. Conferir os seis números, cancelar antes de 30 s da compra lenta, verificar refunded e cancelled em até 10 s, ausência em ambos os catálogos e venda bloqueada. Aos 45 s, conferir os estados preservados, checkedIn histórico do estornado e painel (0 confirmados, 0 pendentes, 0 check-ins, 0 vagas, R$ 0, 1 estornado). Em dois outros eventos, repetir as rajadas e ler cinco confirmados e zero vagas em cada painel em até 10 s. A implementação paralela usa os contratos de F01–F03. A conferência conjunta nas duas interfaces exige ambas as branches integradas.

## Cobertura

| Critério | Item P0D | Evidência a coletar |
| --- | --- | --- |
| F05-AC01 | E2E-GESTAO-01 | Use sessões do titular, confira o texto exato e a diferença de um no contador. |
| F05-AC02 | E2E-GESTAO-02 | Confira a vitrine, as mutações e a consulta F03; na main confira também GET e POST parceiros. |
| F05-AC03 | E2E-GESTAO-03 | Distribua as vendas entre os canais usando F03 na branch e confira todos os valores ao recarregar. |
| F05-AC04 | E2E-GESTAO-04 | Compare GET e POST diretos, sem seguir redirecionamento inicialmente, e releia o evento com A. |
| F05-AC05 | E2E-GESTAO-05 | Abra a URL salva após cada ação e registre controles, estado e mensagens. |
| F05-SEC01 | E2E-GESTAO-06 | Use um caso em estado aplicável por mutação, compare o snapshot do dono antes e depois. |
| NFR02-AC01 | E2E-GESTAO-07 | Cronometre as duas rodadas e conte separadamente as respostas e os totais. |
| NFR02-AC02 | E2E-GESTAO-08 | Compare registros do domínio, respostas das duas compras e vitrine. |
| NFR02-AC03 | E2E-GESTAO-09 | Registre envio e retorno do simulador por identificador sintético, sem gravar cartão. |
| NFR02-AC04 | E2E-GESTAO-10 | Consulte repetidamente e registre os estados com horários relativos. |
| NFR03-AC01 | E2E-GESTAO-11 | Confira as origens das credenciais sem reproduzir seus valores. |
| NFR03-AC02 | E2E-GESTAO-12 | Compare os nomes de campos e os tipos com a seção de interfaces e o contrato de identidade. |
| NFR03-AC03 | E2E-GESTAO-13 | Faça a busca no ambiente isolado e guarde apenas contagens por superfície. |
| NFR03-AC04 | E2E-GESTAO-14 | Inspecione o conjunto final e registre somente nomes de verificações e contagens. |

14 critérios com verificação P0D. O aceite final inclui X09 no ambiente composto.
