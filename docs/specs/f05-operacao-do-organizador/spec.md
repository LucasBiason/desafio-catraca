---
spec_template: 1
feature: F05
ceremony: full
prd_source: docs/prd/functional/F05-operacao-do-organizador.md
---

# F05 — Operação do organizador

## 1. Visão técnica

A página estável de F02 passa a reunir as ações de portaria e os seis indicadores das vendas web e parceiras. A base atual oferece a aplicação e o health check. A implementação da quarta onda depende de F01 para a sessão, de F02 para evento e guarda do titular e de F03 para os contratos transacionais. As regras R03–R05 e R10–R13 vêm do PRD.

## 2. Impacto arquitetural

SPA React → API FastAPI → sessão de F01 → guarda de papel e titularidade de F02 → operação de F03 → PostgreSQL. Na volta, retornar apenas a projeção do evento autorizado. Uma URL ou código conhecido não autoriza leitura. O principal deriva da sessão, nunca de um campo do formulário. Revalidar a autorização ao alterar estado, validar CSRF e usar o escape padrão do React para campos de texto.

## 3. Decisões técnicas

Proposta para aprovação: compor a página React de F02 a partir da API FastAPI, com atualização dos dados após mutação e suporte à recarga da página. Delegar a transação e a leitura agregada a F03 evita contagens divergentes entre canais. O serviço de check-in aplica a política R10 dentro do lock. A política pertence a F05 e deve ser registrada por composição sem importação de F05 pelo núcleo de F03. A ordem de lock do evento antes do ingresso também se aplica ao cancelamento e ao callback.

## 4. Visão de componentes

Em `services/backend/catraca/organizer/`, `router.py` recebe comandos do formulário e chama `require_owned_event(principal,event_id)` de F02. O controlador valida o código como texto opaco e não revela a identidade do comprador. `checkin_policy.py` mapeia condições ordenadas para a decisão. O serviço `check_in(event_id,code,actor)` de F03 fornece a seção crítica. `cancel_event(event_id,actor)` encerra vendas e efetua as transições. `event_metrics(event_id,actor)` produz um snapshot consistente. A página da gestão de F02 consome esses resultados e continua responsável pelos formulários de edição e publicação. Nenhuma rota de negócio é registrada duas vezes.

## 5. Contratos de interface

A SPA exibe seis indicadores, estado e controles aplicáveis em `/organizer/events/{event_id}`. A API fornece essa projeção ao dono em `GET /api/organizer/events/{event_id}` e mantém os comandos `/edit` e `/publish` de F02. F05 acrescenta `POST /api/organizer/events/{event_id}/check-in` com o campo `code` e `POST /api/organizer/events/{event_id}/cancel`. Toda mutação exige sessão e token CSRF. Sem sessão, a API retorna 401 e a SPA direciona ao login. Participante recebe 403. Outro organizador ou evento inexistente recebe 404 indistinguível. CSRF inválido devolve 403 sem mutação. Em um comando processado, a API devolve o resultado com a mensagem da decisão de domínio. A SPA atualiza o painel na mesma URL e exibe o resultado uma vez.

| Ordem R10 | Primeira condição verdadeira | Texto visível |
| --- | --- | --- |
| 1 | Código inexistente ou de outro evento | Ingresso inválido para este evento |
| 2 | Evento cancelado | Evento cancelado |
| 3 | Ingresso em estado diferente de confirmed | Ingresso não confirmado |
| 4 | Entrada já registrada | Ingresso já utilizado |
| 5 | Confirmado e ainda sem entrada | Entrada liberada |

Só a quinta decisão registra entrada. Cancelar publicado fecha as vendas, retira dos catálogos, impede a edição e a republicação (409 nas duas mutações de F02). Repetição do cancelamento conserva o estado e os totais; a SPA mantém o endereço e apresenta o estado atual. Evento cancelado apresenta zero vagas; o painel aceita leitura após cancelamento.

## 6. Modelo de dados

Nenhuma migração própria. O evento guarda titular, capacidade, preço corrente e ciclo draft/published/cancelled. O ingresso preserva canal, preço pago em centavos, status e checked_in_at. F03 usa uma única transação para cancelar o evento, passar pending a cancelled e confirmed a refunded. Declined e estados terminais permanecem. O Backend só aplica o resultado enviado pelo Agente a pending em evento elegível. O cancelamento encerra o trabalho relacionado na mesma transação. A marca histórica de entrada é preservada após estorno. A ordem evento→ingresso serializa a corrida de check-in, compra e cancelamento. Em erro, rollback conserva a situação anterior.

| Indicador | Cálculo na mesma leitura |
| --- | --- |
| Confirmados | Contar confirmed, inclusive com entrada |
| Pendentes | Contar pending |
| Check-ins | Contar confirmed com checked_in_at preenchido |
| Vagas | Zero se cancelado, senão capacidade menos pending e confirmed |
| Receita | Somar preço histórico em centavos dos confirmed, exibindo reais |
| Estornados | Contar refunded |

Sem venda, contagens e soma são zero, e as vagas correspondem à capacidade publicada.

## 7. Estratégia de testes

Em `services/backend/tests/`, combinar testes de contrato, transação com conexões independentes e jornadas de navegador. Navegador real para o dono e sessões independentes para as recusas; F03 prepara compras de canal parceiro na branch, inclusive contendas e grupos do simulador. Comparações que exigem a API HTTP de F04 repetem-se em main. Preparar um clone isolado na revisão avaliada e subir com `./project up`. Usar contas, chave, cartões e eventos fictícios com início no mês seguinte. Usar um banco exclusivo por execução, criar eventos distintos por caso, anotar revisão, horários monotônicos e resultados sanitizados. Recarregar as páginas nas medições. Concluir com `./project gates`, `./project down`, inspeção das portas e containers e nova subida para conferir a seed. Para limpar, descartar apenas o ambiente de teste dedicado. A medição dos prazos usa o simulador padrão.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F05-AC01 | X08: testar código inventado e de outro evento, válido em evento cancelado, ingresso pendente ou recusado, ingresso confirmado novo e repetido. Alinhar duas primeiras leituras do mesmo código | As cinco mensagens de R10 respeitam a precedência da seção 5. Em dupla leitura, uma única entrada é liberada e a outra informa Ingresso já utilizado |
| F05-AC02 | X07/X08: cancelar publicado com um confirmado e um pendente lento e tentar vender, editar e republicar | Evento sai do catálogo, zero vagas, edição e republicação recusadas, confirmed vira refunded e pending vira cancelled em até 10 s. Aos 45 s o retorno tardio conserva ambos |
| F05-AC03 | X08: vender duas unidades a R$ 100, editar e vender uma a R$ 150 em evento de capacidade três; registrar entrada, depois cancelar | Na ordem confirmados, pendentes, check-ins, vagas, receita e estornados: (3,0,0,0,R$ 350,0), após entrada (3,0,1,0,R$ 350,0), após cancelar (0,0,0,0,R$ 0,3) |
| F05-AC04 | X06: guardar URL de A e abrir como A, organizador B, participante e visitante. Repetir POST de cada ação com suas sessões | Somente A lê nome, ingressos e indicadores e altera estado. Respostas de recusa omitem dados privados e A observa o estado preservado |
| F05-AC05 | X07: guardar a URL no rascunho e regressar após editar, publicar, conferir painel, registrar entrada e cancelar | A mesma página concentra as cinco funções, exibe os controles aplicáveis e conserva o acesso do titular depois do cancelamento |
| F05-SEC01 | Forjar POST de edição, publicação, cancelamento e check-in para evento alheio; com A repetir sem token CSRF | Recusa sem exposição e sem mudança de evento ou ingresso. Token CSRF inválido produz 403 |
| NFR02-AC01 | Disparar simultaneamente 30 compras rápidas contra cada um de dois eventos novos com cinco vagas | Cada rodada produz cinco aceites, 25 conflitos e, em até 10 s, cinco confirmados e zero vagas |
| NFR02-AC02 | Alinhar em uma barreira duas compras de canais distintos para uma única vaga | Apenas um ingresso ocupa a vaga, e ambas as leituras indicam zero vagas |
| NFR02-AC03 | Comprar com os finais 0001, 0002, 0003, 0004 e um final diferente | Resposta inicial pendente. Desde o envio ao simulador, 0001 aprova e 0002 recusa em 2–5 s, 0003 aprova e 0004 recusa em 30–40 s, demais recusam em 2–5 s |
| NFR02-AC04 | Cancelar com uma compra rápida confirmada e uma aprovação lenta pendente antes de 30 s | Em até 10 s a rápida está estornada e a lenta cancelada. Aos 45 s desde a compra lenta os estados se conservam |
| NFR03-AC01 | Inspecionar configuração padrão, seed e README | A distribuição contém apenas contas sintéticas e chave de demonstração |
| NFR03-AC02 | Inspecionar cadastro, compra e projeções nos dois canais | Cadastro solicita nome, e-mail e senha. Compra de parceiro recebe buyerEmail e cardNumber. Respostas contêm somente os campos previstos |
| NFR03-AC03 | Exercitar aprovação, recusa e corpo malformado com números sintéticos reconhecíveis | Zero ocorrências do cartão integral em resposta, histórico, banco, filas e diagnósticos |
| NFR03-AC04 | Revisar a seleção de arquivos e os resultados destinados à avaliação | A seleção contém resultados sanitizados e nenhuma credencial real ou log bruto |
