---
spec_template: 1
feature: F01
ceremony: full
prd_source: docs/prd/functional/F01-ambiente-e-identidade.md
---

# F01 — Ambiente e identidade

## 1. Visão técnica

A primeira subida deve deixar três identidades disponíveis e o cadastro aberto somente para participantes. Hoje `catraca/app.py` serve `/healthz`, o Compose inicia `web` e o perfil `checks` oferece gates. O PRD de F01 e os NFR01/NFR03 fundamentam os resultados da seção 7. Esta é uma proposta para revisão.

## 2. Impacto arquitetural

Fluxo de inicialização: `postgres saudável → bootstrap (Alembic, seed) concluído → web pronta`. O worker de pagamentos será acrescentado em F03, na mesma imagem Python. O navegador envia formulários ao domínio `identity`. O middleware resolve o cookie no servidor e entrega `Principal(user_id, role)` aos consumidores. Campos extras de privilégio recebem 422; formulários mutáveis exigem CSRF vinculado à sessão, inclusive a pré-sessão anônima para login/cadastro. Renovar a sessão após autenticar. O risco de reutilização de cookie exige revogação e expiração no servidor, ausência de identificadores nos diagnósticos e cookie Secure sob HTTPS.

## 3. Decisões técnicas

A fundação aprovada usa FastAPI e Python 3.13. Propõe-se organizar o monólito por domínio, renderizar HTML com Jinja2 e escape automático, e usar PostgreSQL 16, SQLAlchemy 2 síncrono, psycopg 3 e Alembic. A escolha das novas dependências é candidata a ADR. Rotas bloqueantes usam `def`. O armazenamento central permite revogar sessões após logout e preservar cadastros na nova subida. Proposta de validade absoluta da sessão: 8 horas. A rede local publica só a porta web em loopback. O comando de parada preserva o volume. `./project` e `/healthz` preservam os contratos do checkout. O manifesto não declara um toolkit de microsserviços; eventual adoção depende de origem e versão reproduzíveis, sem presumir pacote privado no clone público.

## 4. Visão de componentes

No pacote `catraca/identity/`, `routers/account.py` recebe formulários, `controllers/account.py` coordena cadastro, login, leitura e saída, `validators/account.py` verifica credenciais, contexto e papel, e `repositories/accounts.py` e `repositories/sessions.py` isolam transações ORM. `models/user.py` e `models/session.py` guardam entidades. `schemas/register.py` e `schemas/login.py` restringem campos; `serializers/account.py` devolve à view apenas identidade pública e papel. Middleware consulta sessões pelo digest; o navegador recebe só o identificador aleatório no cookie. `bootstrap.py` migra e semeia por chave natural em transação, fora do servidor. Em falha, a subida retorna erro, `web` não fica pronta e o operador pode repetir a subida. `catraca/app.py` compõe os routers. Preservar Swagger e `/openapi.json`.

## 5. Contratos de interface

| Superfície | Entrada e autorização | Resultado esperado |
| --- | --- | --- |
| `GET /register`, `GET /login` | Visitante, sem parâmetros | 200 HTML com formulário e token CSRF |
| `POST /register` | Nome não vazio, e-mail válido, senha não vazia e CSRF. Campos extras proibidos | 303 para `/login`. Entrada inválida 422, e-mail em uso 409, CSRF inválido 403 |
| `POST /login` | E-mail, senha e CSRF | 303 para `/account` com cookie de sessão renovado. Falha de credencial 401 genérica |
| `GET /account` | Sessão válida | 200 HTML com nome e papel. Visitante recebe 303 `/login` |
| `GET /organizer` | Papel organizer | 200 com entrada da gestão. Participante recebe 403, visitante 303 `/login` |
| `POST /logout` | Sessão válida, CSRF correto | Revoga a sessão, expira cookie e responde 303 para `/`; POST protegido sem sessão recebe 401, CSRF inválido 403 |

`Principal(user_id, role)` fornece identificador imutável e papel lido do servidor. F02 consome ambos em X01; F03 usa `user_id` para compras privadas em X02; F05 confere acesso em X06. A chave parceira é fornecida por F04.

## 6. Modelo de dados

`users(id UUID, name, email_normalized UNIQUE, password_hash, role)` restringe papel a `participant` e `organizer`. Cadastro normaliza e-mail com trim e comparação sem distinção de caixa. Hash de senha com Argon2id e salt individual. Violação de unicidade, inclusive sob concorrência, produz rollback e 409. A seed garante A, B e P sem trocar IDs ou senhas já persistidas. `sessions(token_digest UNIQUE, user_id FK, expires_at, revoked_at)` usa instantes UTC, token aleatório de alta entropia e cookie HttpOnly, SameSite=Lax, Path=/ e Secure sob HTTPS. Pré-sessões suportam CSRF antes do login sem conceder papel. Não persistir token de sessão em claro.

## 7. Estratégia de testes

Usar pytest com fixtures sintéticas, TestClient para HTTP e banco PostgreSQL isolado para testar restrições de integridade e revogação. Incluir colisão de e-mail concorrente, expiração, CSRF ausente e replay após saída. O ensaio externo parte do clone e observa o navegador e o processo Compose. Os itens referentes a pagamentos e API exigem os respectivos consumidores integrados; permanecem obrigatórios no fechamento.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F01-AC01 | Partir de clone limpo sem volume prévio, executar `./project up` e autenticar A, B e P em três sessões de navegador isoladas conforme README | Vitrine responde e cada conta exibe sua identidade com os dois organizadores distintos e um participante |
| F01-AC02 | Executar `./project gates`, `./project down`, inspecionar portas e containers do projeto, subir de novo e contar contas da seed por e-mail | Gates retornam zero com testes coletados, portas ficam livres e os três identificadores persistem uma vez cada |
| F01-AC03 | Cadastrar pessoa sintética, autenticar, abrir sua conta, sair, reapresentar o cookie anterior e tentar abrir conta e gestão | Antes da saída a conta mostra a identidade correta. Depois ambas as páginas protegidas negam acesso |
| F01-SEC01 | Cadastrar pelo formulário e repetir o envio incluindo `role=organizer`. Tentar abrir a área de organizadores com o participante válido | Campo extra é recusado com 422, nenhuma conta privilegiada é criada e a conta válida recebe 403 |
| F01-SEC02 | Tentar senha incorreta, cookie aleatório e cookie revogado. Inspecionar corpo de erro e logs procurando a senha e o valor de cookie usados, sem copiá-los | Nenhuma identidade autenticada. Zero correspondências nos diagnósticos e mensagens públicas |
| NFR01-AC01 | Em clone com nome de projeto Compose exclusivo e volume vazio, executar somente `./project up` | Vitrine e três logins disponíveis sem comando de migração ou seed manual |
| NFR01-AC02 | Subir, cadastrar uma pessoa, parar, subir, comparar IDs e contagens das contas da seed e autenticar a pessoa cadastrada | A segunda execução conserva a conta criada e cada conta inicial tem uma única linha com o mesmo ID |
| NFR01-AC03 | Antes de parar, registrar portas publicadas do projeto. Após `./project down`, sondá-las e filtrar `docker ps` pela etiqueta do projeto | Todas recusam conexão e a lista de containers ativos desse projeto fica vazia |
| NFR01-AC04 | Em clone da revisão integrada de main executar `./project gates` e observar os comandos e a contagem do pytest | Lint, formato e testes coletados terminam com código zero |
| NFR01-AC05 | Após integrar F03, iniciar com parâmetros padrão sem segredos externos, comprar na vitrine com final 0001 e recarregar Meus ingressos | Compra registra pendente e confirma em até cinco segundos pelo simulador local |
| NFR03-AC01 | Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 | Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem |
| NFR03-AC02 | Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota | Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status |
| NFR03-AC03 | Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado | Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino |
| NFR03-AC04 | Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar | Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos |
