---
spec_template: 1
feature: F02
ceremony: full
prd_source: docs/prd/functional/F02-eventos-e-catalogo.md
---

# F02 — Eventos e catálogo

## 1. Visão técnica

O organizador cria um rascunho, revisa os campos e publica no mesmo endereço. Visitantes consultam a vitrine. A onda 2 recebe a identidade F01 e oferece evento e elegibilidade a F03–F05. O checkout contém apenas a base HTTP. As regras R01, R02, R04 e R13 vêm da feature F02 e do índice do PRD. A presente especificação é candidata.

## 2. Impacto arquitetural

`Principal → router de gestão → autorização por papel e titular → transação de evento → página do dono`. Na leitura pública, `list_published()` seleciona eventos publicados, inclusive esgotados. Somente a projeção pública chega ao HTML. O servidor deriva o titular da sessão, ignora qualquer identidade sugerida e rejeita campos extras no formulário. Outra conta não obtém título, ID interno de usuário ou detalhes da gestão ao adivinhar a URL. Escape automático ao renderizar nome e local. Toda mutação web exige CSRF.

## 3. Decisões técnicas

A fundação aprovada usa Python e FastAPI. A extensão proposta, candidata a ADR, organiza os domínios no monólito e adota SSR em Jinja2, ORM SQLAlchemy 2 síncrono e migrações Alembic em PostgreSQL 16. ID imutável na URL evita invalidá-la ao renomear. O formulário exibe explicitamente seu fuso e envia instante com deslocamento; persistir e comparar em UTC. Converter valor decimal em centavos sem ponto flutuante, rejeitando precisão superior a duas casas. Na onda 2 o titular pode editar/publicar com bloqueio da linha. Em F03, a transação compartilhada de compra, edição e cancelamento bloqueia primeiro essa mesma linha, então lê ocupação e efetua a mutação. A venda guarda o preço daquele instante; assim uma edição não altera vendas anteriores.

## 4. Visão de componentes

`catraca/events/routers/events.py` recebe listas, criação, leitura, edição e publicação. `controllers/events.py` coordena cada solicitação. `schemas/event_form.py` valida forma e tipos; `validators/events.py` verifica obrigatoriedade, data, titular e transição. `repositories/events.py` filtra por dono ou publicação e controla a transação ORM. `models/event.py` define restrições de integridade e chave estrangeira. `serializers/events.py` forma `EventView` e a projeção pública sem titular. Cada rota renderiza só o DTO autorizado. `catraca/app.py` monta routers e mantém a documentação OpenAPI. O validador usa identidade F01. F03 oferece `availability(event_id)` e a guarda de lotação na edição; F04 projeta apenas os campos do contrato parceiro; F05 monta as operações do dono no mesmo endereço.

## 5. Contratos de interface

| Operação HTML | Entrada e acesso | Sucesso e recusas |
| --- | --- | --- |
| `GET /` | Público | 200 com nome, início, local e preço de publicados. Após F03 inclui disponibilidade |
| `GET /organizer/events` | Organizador autenticado | 200 com seus eventos e formulário de criação |
| `POST /organizer/events` | Organizador; nome, início com data/hora/fuso, local, lotação inteira positiva, preço positivo e CSRF | 303 para a gestão do novo rascunho. Formulário inválido 422 |
| `GET /organizer/events/{event_id}` | Dono, UUID | 200 com dados do evento, estado e formulários permitidos |
| `POST /organizer/events/{event_id}/edit` | Dono, mesmos campos obrigatórios, CSRF | 303 para a mesma URL; dados inválidos 422, cancelado 409 |
| `POST /organizer/events/{event_id}/publish` | Dono e CSRF | 303 para a mesma URL; repetir em publicado mantém o estado, cancelado recebe 409 |

Gestão sem sessão recebe 303 para `/login` no GET e 401 no POST. Participante recebe 403. Outro organizador ou ID inexistente recebe 404 genérico. CSRF inválido recebe 403. Nenhuma recusa altera o registro. Os contratos internos `require_owned_event(principal,event_id)` e `list_published()` oferecem `EventView(id,name,starts_at,location,capacity,price_cents,status)` com ID convertido a string nas interfaces. Em F03 a compra revalida elegibilidade sob o bloqueio de escrita; a leitura de vitrine isolada não reserva vaga.

## 6. Modelo de dados

`events(id UUID, owner_id FK users.id, name, starts_at TIMESTAMPTZ, location, capacity integer, price_cents integer, status)` exige campos presentes, textos não vazios, lotação ≥ 1 e centavos > 0. Medir início futuro a cada criação/edição com relógio injetável. `draft → published → cancelled`; o cancelamento é operado por F05 com a operação transacional de F03. Cancelado é terminal. As restrições do banco e o rollback preservam todos os campos quando uma validação ou commit falha. A titularidade e o ID são imutáveis. A migração incremental mantém contas F01.

## 7. Estratégia de testes

Usar pytest com relógio fixo nos limites (agora e um instante depois), formulário HTML e integração em PostgreSQL. Exercitar controle de acesso com cookies separados e CSRF correto para isolar a decisão de titularidade. A suíte da onda 2 comprova gestão e seleção local. A prova completa de venda requer F03, as três rotas parceiras requerem F04 e cancelamento pela gestão requer F05. O contrato distingue o momento de cada execução.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F02-AC01 | Criar e editar removendo individualmente nome, início, local, lotação e preço. Repetir com ontem, lotação zero ou 1,5 e preço zero. Salvar por fim um evento futuro com duas vagas a R$ 100 | Receber 422 nos casos inválidos, preservar todos os campos da última edição válida e obter um único evento válido a 10000 centavos |
| F02-AC02 | Como dono, criar rascunho, conferir vitrine anônima e publicar. Na composição com F03–F05 repetir leitura nos dois catálogos e tentativa de compra em rascunho, publicado com vaga e cancelado | Apenas o publicado figura nas duas listagens e permite compra com vaga. O esgotado publicado continua listado sem permitir nova compra |
| F02-AC03 | Criar dois eventos como A, copiar os dois links, publicar apenas o primeiro, sair e entrar como A e reabrir cada link | Os endereços são distintos e continuam apontando para os mesmos eventos e estados |
| F02-SEC01 | Executar X01 com A e B da seed. A publica, B abre sua lista e o link de A, tenta editar e publicar com CSRF válido e lê a vitrine pública. Reabrir como A | B vê a oferta pública, mas o evento está ausente da lista de gestão. A URL e mutações de B retornam 404, e o dono confere os dados intactos |
| NFR03-AC01 | Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 | Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem |
| NFR03-AC02 | Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota | Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status |
| NFR03-AC03 | Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado | Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino |
| NFR03-AC04 | Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar | Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos |

O cabeçalho funcional de F02 aponta NFR03. Os cabeçalhos transversais de NFR01 e NFR02 também incluem F02: rodar o ciclo NFR01-AC01 a NFR01-AC05 no ambiente de composição e verificar que o catálogo usa a mesma persistência após a nova subida. Em NFR02-AC01 e NFR02-AC02 a lotação do evento é a base das duas rajadas e da disputa entre canais. NFR02-AC03 exige tempos reais do simulador e NFR02-AC04 exige ausência do cancelado nas ofertas após o retorno tardio. Esses resultados exigem os consumidores e integram a homologação completa.
