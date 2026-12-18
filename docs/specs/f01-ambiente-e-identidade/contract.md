# Contrato de verificação — F01 — Ambiente e identidade

## Pré-requisitos

Usar clone isolado da revisão, nome de projeto Compose exclusivo, Docker, README, três contas sintéticas A/B/P, sessões de navegador separadas e e-mail novo por execução. Registrar revisão, código de saída, estado antes/depois e contagens. Na inspeção de persistência, usar somente leitura no banco de teste. Usar `./project up`, `./project gates` e `./project down` no clone de teste. Fazer a navegação na SPA por navegador real e os testes do contrato de identidade pelo proxy da mesma origem. Casos que mencionam features posteriores exigem sua integração; o fechamento global depende dessas provas.

## Itens

- **E2E-F01-01** (P0D, cobre F01-AC01) — Partir de clone limpo sem volume prévio, executar `./project up` e autenticar A, B e P em três sessões de navegador isoladas conforme README → A vitrine React é acessível, a API responde no mesmo endereço publicado e cada conta exibe sua identidade com os dois organizadores distintos e um participante. Modo: ensaio externo em ambiente isolado.

- **E2E-F01-02** (P0D, cobre F01-AC02) — Executar `./project gates` e `./project down`, inspecionar porta e contêineres, subir de novo e contar contas da seed por e-mail → Gates de frontend e backend retornam zero com testes executados, a porta fica livre e os três identificadores persistem uma vez cada. Modo: ensaio externo em ambiente isolado.

- **E2E-F01-03** (P0D, cobre F01-AC03) — Cadastrar pessoa sintética, autenticar, abrir sua conta, sair, reapresentar o cookie anterior e tentar abrir conta e gestão → Antes da saída a conta mostra a identidade correta. Depois a API responde 401 e a interface encaminha ambas as páginas ao login. Modo: ensaio externo em ambiente isolado.

- **E2E-F01-04** (P0D, cobre F01-SEC01) — Cadastrar pelo formulário e repetir o envio incluindo `role=organizer`. Tentar abrir a área de organizadores com o participante válido → A API recusa o campo extra com 422, nenhuma conta privilegiada é criada e a gestão de uma conta participante recebe 403 sem mostrar dados protegidos. Modo: ensaio externo em ambiente isolado.

- **E2E-F01-05** (P0D, cobre F01-SEC02) — Tentar senha incorreta, cookie aleatório e cookie revogado. Inspecionar corpo de erro e logs procurando a senha e o valor de cookie usados, sem copiá-los → Nenhuma identidade autenticada. Zero correspondências nos diagnósticos e mensagens públicas. Modo: verificação independente na revisão correspondente.

- **E2E-F01-06** (P0D, cobre NFR01-AC01) — Em clone com nome de projeto Compose exclusivo e volume vazio, executar somente o comando de subida, inspecionar o bootstrap e as portas publicadas → O banco está saudável antes do bootstrap. O backend sobe após as migrações e a seed. O frontend inicia após a saúde do backend e publica a única porta local. Vitrine e três logins disponíveis sem preparação manual. Modo: verificação independente na revisão correspondente.

- **E2E-F01-07** (P0D, cobre NFR01-AC02) — Subir, cadastrar uma pessoa, parar, subir, comparar IDs e contagens das contas da seed e autenticar a pessoa cadastrada → A segunda execução conserva a conta criada e cada conta inicial tem uma única linha com o mesmo ID. Modo: verificação independente na revisão correspondente.

- **E2E-F01-08** (P0D, cobre NFR01-AC03) — Antes de parar, registrar portas publicadas do projeto. Após `./project down`, sondá-las e filtrar `docker ps` pela etiqueta do projeto → Todas recusam conexão e a lista de containers ativos desse projeto fica vazia. Modo: verificação independente na revisão correspondente.

- **E2E-F01-09** (P0D, cobre NFR01-AC04) — Em clone da revisão integrada de main executar `./project gates` e observar as duas etapas → Build e verificações do frontend e testes automatizados do backend terminam com código zero. Modo: verificação independente na revisão correspondente.

- **E2E-F01-10** (P0D, cobre NFR01-AC05) — Após integrar F03, iniciar com parâmetros padrão sem segredos externos, comprar na vitrine com final 0001 e recarregar Meus ingressos → Compra registra pendente e confirma em até cinco segundos pelo simulador local. Modo: verificação independente na revisão correspondente.

- **E2E-F01-11** (P0D, cobre NFR03-AC01) — Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 → Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem. Modo: verificação independente na revisão correspondente.

- **E2E-F01-12** (P0D, cobre NFR03-AC02) — Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota → Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status. Modo: verificação independente na revisão correspondente.

- **E2E-F01-13** (P0D, cobre NFR03-AC03) — Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado → Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino. Modo: verificação independente na revisão correspondente.

- **E2E-F01-14** (P0D, cobre NFR03-AC04) — Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar → Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos. Modo: verificação independente na revisão correspondente.

- **E2E-F01-15** (P0D, cobre F01-SEC03) — Em navegador com sessões isoladas, cadastrar e autenticar partindo de `next=/events/{uuid}` válido. Verificar ausência de autenticação após cadastro e antes de login. Repetir com destino ausente, URL absoluta de origem fictícia, endereço iniciado por duas barras, separador alternativo ou codificado, travessia, parâmetros/fragmento no destino e UUID inválido. Executar também login comum e tentativa inválida → Apenas caminho de evento válido retorna ao evento após login. Os demais casos mantêm a origem local e abrem a conta depois de login válido. Nenhuma tentativa de login inválida inicia uma sessão. Modo: navegador real com catálogo e autenticação; verificar o destino após cada navegação.

## Cobertura

Cada item relaciona um critério à ação de verificação e ao seu oráculo. Coletar apenas status HTTP, contagens, estados e capturas sanitizadas. Em X01 fornecer sessões A e B para que F02 prove isolamento na lista e URL. Em X02 fornecer conta nova à compra e confronto com outra conta. Em X06 fornecer visitante, participante e organizador para o ensaio de bloqueio da gestão em F05.
