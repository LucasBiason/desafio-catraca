---
spec_template: 1
feature: F02
ceremony: full
prd_source: docs/prd/functional/F02-eventos-e-catalogo.md
---

# F02 — Eventos e catálogo

## 1. Visão técnica

O organizador acompanha os próprios eventos em uma tabela, inicia a criação em um endereço separado e usa a página de cada evento para revisar os campos e publicar. Visitantes consultam a vitrine. A onda 2 recebe a identidade F01 e oferece evento e elegibilidade a F03–F05. O checkout contém apenas a base HTTP. As regras R01, R02, R04 e R13 vêm da feature F02 e do índice do PRD. A presente especificação é candidata.

## 2. Impacto arquitetural

`Frontend React → API FastAPI → autorização por papel e titular → transação de evento → projeção do dono`. Na leitura pública, `list_published()` seleciona eventos publicados, inclusive esgotados. A API da vitrine devolve apenas a projeção pública. Os links da vitrine identificam o detalhe de cada oferta. O visitante sem sessão é direcionado ao login com o destino validado de F01. O servidor deriva o titular da sessão, ignora qualquer identidade sugerida e rejeita campos extras no formulário. Outra conta não obtém título, ID interno de usuário ou detalhes da gestão ao adivinhar a URL. O frontend renderiza nome e local como texto, com o escape padrão do React. Toda mutação web exige CSRF.

## 3. Decisões técnicas

O backend Python/FastAPI expõe os dados do domínio. O frontend React mantém as páginas e usa o proxy de mesma origem. A extensão proposta mantém SQLAlchemy 2 síncrono e migrações Alembic em PostgreSQL 16. ID imutável na URL evita invalidá-la ao renomear. O formulário exibe explicitamente seu fuso e envia instante com deslocamento; persistir e comparar em UTC. Converter valor decimal em centavos sem ponto flutuante, rejeitando precisão superior a duas casas. Na onda 2 o titular pode editar/publicar com bloqueio da linha. Em F03, a transação compartilhada de compra, edição e cancelamento bloqueia primeiro essa mesma linha, então lê ocupação e efetua a mutação. A venda guarda o preço daquele instante, que uma edição posterior preserva. O Backend mantém a disponibilidade e aplica os efeitos dos resultados enviados pelo Agente de F03.

## 4. Visão de componentes

`services/backend/catraca/events/routers/events.py` recebe listas, criação, leitura, edição e publicação. `controllers/events.py` coordena cada solicitação. `schemas/event_form.py` valida forma e tipos; `validators/events.py` verifica obrigatoriedade, data, titular e transição. `repositories/events.py` filtra por dono ou publicação e controla a transação ORM. `models/event.py` define restrições de integridade e chave estrangeira. `serializers/events.py` forma `EventView` e a projeção pública sem titular. Cada operação da API devolve apenas o DTO autorizado. O frontend usa essa projeção para montar a vitrine e as páginas de gestão em `services/frontend/`. `services/backend/catraca/app.py` monta routers e mantém a documentação OpenAPI. O validador usa identidade F01. F03 oferece `availability(event_id)` e a guarda de lotação na edição; F04 projeta apenas os campos do contrato parceiro; F05 monta as operações do dono no mesmo endereço.

## 5. Contratos de interface

A SPA usa `/`, `/events/:eventId`, `/organizer/events`, `/organizer/events/new` e `/organizer/events/{event_id}` para vitrine, detalhe do evento, lista de gestão, formulário de criação e detalhe de gestão. Um visitante que seleciona evento na vitrine ou abre o seu endereço é direcionado a `/login` com o parâmetro `next` de F01. O detalhe exige sessão e usa `GET /api/events`, filtrando pelo UUID recebido na rota. Assim, a seleção usa a mesma projeção já publicada no catálogo. Se o ID for inválido ou não corresponder a uma oferta disponível no catálogo, a SPA apresenta evento indisponível e oferece retorno à vitrine. Não há nova rota de backend nem acesso aos dados da gestão. A API existente fornece os dados e recebe as mutações pela mesma origem.

Em `/organizer/events`, a tabela Meus eventos usa `GET /api/organizer/events` para apresentar os eventos do dono. Cada linha exibe identificação pelo nome, data e horário, local, lotação, preço em reais, status e ação de edição ou visualização. Os estados rascunho, publicado e cancelado têm rótulos textuais. A ação abre o endereço de gestão identificado pelo UUID. Após uma edição válida, a navegação retorna à tabela com os dados persistidos. Erros mantêm o formulário e a mensagem de validação. Eventos cancelados continuam visíveis para o dono e preservam as restrições de edição/publicação. A tabela mantém cabeçalhos associados às colunas e ações identificáveis por teclado.

O botão Novo evento abre `/organizer/events/new`, página exclusiva para o formulário de criação. Após validar e confirmar o POST existente da API, a SPA navega à gestão do novo rascunho. Ao voltar à lista, o rascunho aparece com seus valores e estado. O formulário preserva as regras atuais de dados, autorização e CSRF. A lista e a criação são restritas a organizadores autenticados. A SPA encaminha o visitante ao login e recusa o participante sem renderizar dados de gestão ou formulário. O backend continua responsável por autorização e titularidade, inclusive para chamadas diretas.

| Operação da API | Entrada e acesso | Sucesso e recusas |
| --- | --- | --- |
| `GET /api/events` | Público | 200 com nome, início, local e preço de publicados. Após F03 inclui disponibilidade |
| `GET /api/organizer/events` | Organizador autenticado | 200 com os eventos do titular |
| `POST /api/organizer/events` | Organizador com nome, início com data/hora/fuso, local, lotação inteira positiva, preço positivo e CSRF | 201 com o novo rascunho e seu ID. A SPA navega à gestão do rascunho. Dados inválidos retornam 422 |
| `GET /api/organizer/events/{event_id}` | Dono, UUID | 200 com os dados do evento e seu estado |
| `POST /api/organizer/events/{event_id}/edit` | Dono com os mesmos campos obrigatórios e CSRF | 200 com os dados atualizados, 422 com dados inválidos ou 409 em cancelado |
| `POST /api/organizer/events/{event_id}/publish` | Dono e CSRF | 200 com o estado publicado, inclusive em repetição, ou 409 em cancelado |

Gestão sem sessão recebe 401 na API e direciona a pessoa ao login na SPA. Participante recebe 403 na API. Outro organizador ou ID inexistente recebe 404 genérico na API e a mesma mensagem na SPA. CSRF inválido recebe 403. Nenhuma recusa altera o registro. Edição e publicação bem-sucedidas atualizam a página no mesmo endereço. Os contratos internos `require_owned_event(principal,event_id)` e `list_published()` oferecem `EventView(id,name,starts_at,location,capacity,price_cents,status)` com ID convertido a string nas interfaces. Em F03 a compra revalida elegibilidade sob o bloqueio de escrita; a leitura de vitrine isolada não reserva vaga.

## 6. Modelo de dados

`events(id UUID, owner_id FK users.id, name, starts_at TIMESTAMPTZ, location, capacity integer, price_cents integer, status)` exige campos presentes, textos não vazios, lotação ≥ 1 e centavos > 0. Medir início futuro a cada criação/edição com relógio injetável. `draft → published → cancelled`; o cancelamento é operado por F05 com a operação transacional de F03. Cancelado é terminal. As restrições do banco e o rollback preservam todos os campos quando uma validação ou commit falha. A titularidade e o ID são imutáveis. A migração incremental mantém contas F01.

## 7. Estratégia de testes

Usar pytest com relógio fixo nos limites (agora e um instante depois), navegador exercitando os formulários pela API real e integração em PostgreSQL. Exercitar controle de acesso com cookies separados e CSRF correto para isolar a decisão de titularidade. A suíte da onda 2 comprova gestão e seleção local. A prova completa de venda requer F03, as três rotas parceiras requerem F04 e cancelamento pela gestão requer F05. O contrato distingue o momento de cada execução.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F02-AC01 | Criar e editar removendo individualmente nome, início, local, lotação e preço. Repetir com ontem, lotação zero ou 1,5 e preço zero. Salvar por fim um evento futuro com duas vagas a R$ 100 | Receber 422 nos casos inválidos, preservar todos os campos da última edição válida e obter um único evento válido a 10000 centavos |
| F02-AC02 | Como dono, criar rascunho, conferir vitrine anônima e publicar. Na composição com F03–F05 repetir leitura nos dois catálogos e tentativa de compra em rascunho, publicado com vaga e cancelado | Apenas o publicado figura nas duas listagens e permite compra com vaga. O esgotado publicado continua listado sem permitir nova compra |
| F02-AC03 | Criar dois eventos como A, copiar os dois links, publicar apenas o primeiro, sair e entrar como A e reabrir cada link | Os endereços são distintos e continuam apontando para os mesmos eventos e estados |
| F02-AC04 | Publicar duas ofertas distintas. Abrir cada detalhe na vitrine com e sem sessão, recarregar e consultar IDs de rascunho, cancelado, inexistente e malformado | Visitante segue ao login com destino do evento escolhido. Autenticado abre e recarrega o mesmo evento, identificado pela projeção pública. IDs indisponíveis exibem mensagem sem dados privados nem controles de compra |
| F02-AC05 | Em navegador, como organizador A, conferir lista vazia, criar pelo botão Novo evento, verificar endereço do rascunho e sua linha, publicar e editar por sua ação. Criar evento diferente como B, conferir listas isoladas e repetir as rotas de listagem e criação sem sessão e como participante. Após F05, cancelar um evento e abrir a visualização | A tabela exibe identificação, data/horário, local, lotação, preço, status e ação de cada evento do titular. A criação ocorre em página separada, a edição válida retorna automaticamente à tabela e a linha atualiza após edição/publicação. A ação abre o UUID correto. O cancelado permanece apenas com ações permitidas. Visitante é levado ao login e participante recebe recusa, sem exposição de dados ou formulário |
| F02-SEC01 | Executar X01 com A e B da seed. A publica, B abre sua lista e o link de A, tenta editar e publicar com CSRF válido e lê a vitrine pública. Reabrir como A | B vê a oferta pública, mas o evento está ausente da lista de gestão. A API retorna 404 ao consultar ou alterar o evento como B. A SPA apresenta a mensagem genérica, e o dono confere os dados intactos |
| NFR03-AC01 | Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 | Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem |
| NFR03-AC02 | Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota | Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status |
| NFR03-AC03 | Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado | Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino |
| NFR03-AC04 | Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar | Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos |

O cabeçalho funcional de F02 aponta NFR03. Os cabeçalhos transversais de NFR01 e NFR02 também incluem F02: rodar o ciclo NFR01-AC01 a NFR01-AC05 no ambiente de composição e verificar que o catálogo usa a mesma persistência após a nova subida. Em NFR02-AC01 e NFR02-AC02 a lotação do evento é a base das duas rajadas e da disputa entre canais. NFR02-AC03 exige tempos reais do simulador e NFR02-AC04 exige ausência do cancelado nas ofertas após o retorno tardio. Esses resultados exigem os consumidores e integram a homologação completa.
