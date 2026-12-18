# Contrato de verificação — F02 — Eventos e catálogo

## Pré-requisitos

Usar clone isolado da revisão, nome de projeto Compose exclusivo, Docker, README, três contas sintéticas A/B/P, sessões de navegador separadas e e-mail novo por execução. Registrar revisão, código de saída, estado antes/depois e contagens. Na inspeção de persistência, usar somente leitura no banco de teste. Ao finalizar, executar `./project down` no clone de teste. Casos que mencionam features posteriores exigem sua integração; o fechamento global depende dessas provas.

## Itens

- **E2E-F02-01** (P0D, cobre F02-AC01) — Criar e editar removendo individualmente nome, início, local, lotação e preço. Repetir com ontem, lotação zero ou 1,5 e preço zero. Salvar por fim um evento futuro com duas vagas a R$ 100 → Receber 422 nos casos inválidos, preservar todos os campos da última edição válida e obter um único evento válido a 10000 centavos. Modo: ensaio externo em ambiente isolado.

- **E2E-F02-02** (P0D, cobre F02-AC02) — Como dono, criar rascunho, conferir vitrine anônima e publicar. Na composição com F03–F05 repetir leitura nos dois catálogos e tentativa de compra em rascunho, publicado com vaga e cancelado → Apenas o publicado figura nas duas listagens e permite compra com vaga. O esgotado publicado continua listado sem permitir nova compra. Modo: ensaio externo em ambiente isolado.

- **E2E-F02-03** (P0D, cobre F02-AC03) — Criar dois eventos como A, copiar os dois links, publicar apenas o primeiro, sair e entrar como A e reabrir cada link → Os endereços são distintos e continuam apontando para os mesmos eventos e estados. Modo: ensaio externo em ambiente isolado.

- **E2E-F02-04** (P0D, cobre F02-SEC01) — Executar X01 com A e B da seed. A publica, B abre sua lista e o link de A, tenta editar e publicar com CSRF válido e lê a vitrine pública. Reabrir como A → B vê a oferta pública, mas o evento está ausente da lista de gestão. A API retorna 404 ao consultar ou alterar o evento como B. A SPA apresenta a mensagem genérica, e o dono confere os dados intactos. Modo: ensaio externo em ambiente isolado.

- **E2E-F02-05** (P0D, cobre NFR03-AC01) — Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 → Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem. Modo: verificação independente na revisão correspondente.

- **E2E-F02-06** (P0D, cobre NFR03-AC02) — Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota → Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status. Modo: verificação independente na revisão correspondente.

- **E2E-F02-07** (P0D, cobre NFR03-AC03) — Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado → Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino. Modo: verificação independente na revisão correspondente.

- **E2E-F02-08** (P0D, cobre NFR03-AC04) — Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar → Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos. Modo: verificação independente na revisão correspondente.

- **E2E-F02-09** (P0D, cobre F02-AC02) — Em X03, criar rascunho futuro com duas vagas a R$ 100, tentar comprar, publicar, comprar duas vezes e confirmar, tentar reduzir para uma vaga, editar para três vagas a R$ 150 e confirmar uma terceira compra → compra do rascunho recusada, redução recusada sem mudança e receita de R$ 350. Modo: após F03, usar a vitrine e verificar os snapshots; conferir painel após F05.

- **E2E-F02-10** (P0D, cobre F02-AC02) — Em X04, confrontar a mesma oferta em rascunho, publicada e cancelada na vitrine e em `GET /api/partner/events` com chave de demonstração → ausente, presente com mesmos ID, início e preço em centavos, depois ausente. Modo: operar a gestão como dono após integrar F04 e F05 e guardar somente as projeções públicas.

- **E2E-F02-11** (P0D, cobre F02-AC03) — Em X07, guardar a URL, publicar, cancelar, reabri-la como dono e tentar editar, comprar e republicar → URL exibe o mesmo evento cancelado, edição e publicação recebem 409 e compra de parceiro recebe 404 event_not_available, sem nova vaga ocupada. Modo: após F03–F05, recarregar gestão e listagens.

- **E2E-F02-12** (P0D, cobre F02-AC04) — Publicar duas ofertas distintas, manter outra em rascunho e selecionar cada oferta pela vitrine em sessões anônima e autenticada. Recarregar o detalhe autenticado, abrir UUID de rascunho, inexistente e inválido. Após F05, cancelar um publicado e abrir o endereço novamente → O visitante segue ao login com o caminho do mesmo evento, e o autenticado vê somente sua projeção pública correta e estável. Eventos fora do catálogo exibem indisponibilidade sem controles de compra. Modo: navegador real e inspeção de GET /api/events.

- **E2E-F02-13** (P0D, cobre F02-AC05) — Em navegador, entrar como organizador A e abrir Meus eventos. Clicar Novo evento, conferir a rota `/organizer/events/new`, criar rascunho e voltar à lista. Verificar colunas, status, valores e ação que abre seu UUID. Editar, conferir o retorno automático à tabela com os dados preservados após recarga, reabrir o UUID, publicar e conferir as mudanças. Criar outro evento na sessão de B, confrontar as listas. Tentar abrir a lista e o formulário sem sessão e como participante. Após F05, cancelar um evento de A e abrir sua visualização → A tabela apresenta nome, data e horário, local, lotação, preço, status e ação para cada evento próprio. A criação abre formulário separado e conserva o novo rascunho. A edição válida retorna automaticamente à tabela com a linha correta atualizada, e a publicação também atualiza seu status. Nenhum evento alheio aparece. O visitante segue ao login e o participante recebe recusa sem dados de gestão ou formulário. O cancelado permanece visível ao dono com suas restrições. Modo: navegador real usando as APIs existentes.

## Cobertura

Cada item relaciona um critério à ação de verificação e ao seu oráculo. Coletar apenas status HTTP, contagens, estados e capturas sanitizadas. X01 é exercitado em E2E-F02-04. Na composição X03, tentar comprar rascunho, publicar, comprar e editar preço e lotação com vagas ocupadas. Verificar preço anterior preservado e redução abaixo da ocupação recusada. Em X04, comparar id, início e preço nas listagens web e parceira em rascunho, publicado e cancelado. Em X07, reabrir a URL anterior ao cancelamento, cancelar e tentar editar, vender e republicar. A URL permanece identificando o evento e nenhuma tentativa reabre a venda.
