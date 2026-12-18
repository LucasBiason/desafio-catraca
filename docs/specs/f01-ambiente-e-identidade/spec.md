---
spec_template: 1
feature: F01
ceremony: full
prd_source: docs/prd/functional/F01-ambiente-e-identidade.md
---

# F01 — Ambiente e identidade

## 1. Visão técnica

O primeiro comando de subida deve deixar a vitrine, a API e as três identidades de demonstração disponíveis. A fundação separa frontend React, backend FastAPI e PostgreSQL em serviços Docker Compose. A vitrine, o cadastro, o login, a conta e a entrada da gestão são páginas do frontend. O backend mantém identidade, sessão e autorização. O PRD F01 e os NFR01/NFR03 definem a prova da seção 7.

## 2. Impacto arquitetural

```mermaid
flowchart LR
    browser[Navegador] -->|Loopback / SPA| frontend[Frontend React em Nginx]
    frontend -->|HTTP /api| backend[Backend FastAPI]
    backend --> db[(PostgreSQL)]
    db -->|Saúde TCP| bootstrap[Bootstrap]
    bootstrap -->|Migrações e seed concluídas| backend
    backend -->|Saúde| frontend
```

O Compose publica só o frontend em loopback. O Nginx serve a aplicação React e encaminha `/api` para o backend, preservando a mesma origem para o navegador. O backend abre as transações de identidade e consulta o papel pela sessão, nunca pelo formulário. O cookie guarda o identificador opaco com HttpOnly e SameSite=Lax. Em HTTPS o cookie usa Secure. O token CSRF vinculado à sessão protege operações mutáveis, inclusive cadastro e login com pré-sessão anônima. A interface guarda o token CSRF em memória. A autenticação rotaciona a sessão, e o logout revoga o identificador no servidor. A F03 acrescentará o Agente como serviço de simulação assíncrona de pagamentos. O Backend controla as transições de eventos e ingressos. O Agente usa somente a interface privada do Backend. A operação de F01 abrange frontend, backend, bootstrap e banco.

## 3. Decisões técnicas

- **Operação.** Docker e Compose orquestram as imagens em `infra/compose.yaml`. O executável `./project` oferece up, down, gates, help, config, build, ps, logs e test. Cada microsserviço possui Dockerfile, Compose, entrypoint, Makefile e testes próprios. O nome do projeto Compose isola recursos e volumes. Perfis de navegador separados isolam a sessão quando duas instâncias usam o mesmo host.
- **Inicialização.** O entrypoint POSIX do backend encaminha o modo `prod` ao Uvicorn, `initialize` à preparação do banco e `gates` às verificações. O comando final usa `exec` para receber sinais de parada. Só o serviço `bootstrap` executa as migrações Alembic e a seed depois da saúde TCP do PostgreSQL. Uma falha no bootstrap impede a subida do backend e, por consequência, do frontend. A parada preserva o volume.
- **Frontend.** React 19, TypeScript, Vite e Tailwind CSS 4 usam tokens semânticos e componentes consistentes com o Synapse UI. A imagem de execução usa Nginx em porta interna 8080. A porta do navegador é 8000 por padrão no loopback e pode ser alterada por `CATRACA_PORT`. A SPA preserva navegação direta em `/login`, `/register`, `/account` e `/organizer`. Formulários têm rótulos, foco visível e mensagens de erro acessíveis. A interface delega autorização e persistência ao backend. O fluxo de login preserva somente o destino interno permitido definido na seção 5.
- **Backend.** Python 3.13 e FastAPI em porta interna 8000, com SQLAlchemy 2 síncrono, psycopg 3 e Alembic em PostgreSQL 16. A sessão expira em 8 horas. O backend preserva a rota de saúde e o contrato OpenAPI. O serviço só recebe tráfego da rede interna definida no Compose.

## 4. Visão de componentes

| Componente | Responsabilidade |
| --- | --- |
| Frontend em `services/frontend/` | Renderizar rotas e controles React com os tokens e padrões visuais definidos. Exibir recusas e encaminhar visitantes ao login ao receber 401. Consumir a API por caminho relativo. |
| Proxy Nginx | Servir os arquivos da SPA e encaminhar `/api` para o backend, preservando cookies e códigos HTTP. |
| `services/backend/catraca/app.py` e `services/backend/catraca/identity/routers/account.py` | Compor ASGI, saúde, OpenAPI e rotas JSON. Receber formulários codificados e publicar somente os campos previstos. |
| `controllers/account.py`, `validators/account.py`, `schemas/` e `serializers/account.py` | Coordenar jornada, validar credenciais e CSRF, restringir dados aceitos e projetar apenas nome e papel. |
| `models/` e `repositories/` | Guardar contas e sessões. Resolver token pelo digest. A unidade de trabalho assegura rotação e revogação na mesma transação quando aplicável. |
| `services/backend/catraca/bootstrap.py` | Aplicar migrações e seed idempotente no serviço de inicialização. O backend inicia após conclusão com sucesso. |

## 5. Contratos de interface

O navegador acessa a porta publicada pelo frontend. A SPA renderiza HTML e usa a API na mesma origem. O backend responde JSON nas leituras, autenticação e falhas, e corpo vazio no logout bem-sucedido. As operações POST de identidade recebem `application/x-www-form-urlencoded`.

| Superfície | Entrada e autorização | Resultado esperado |
| --- | --- | --- |
| `GET /`, `GET /register`, `GET /login`, `GET /account`, `GET /organizer` no frontend | Navegação direta na SPA | Exibe a página correspondente. Acesso protegido sem sessão leva a `/login`. Um participante recebe uma tela de recusa ao abrir a gestão. |
| `GET /api/identity/session` | Sessão opcional | 200 com `{user: {name, role}}` ou `{user: null}`. |
| `GET /api/identity/csrf` | Sessão opcional | 200 com `{csrf}`. Emite uma pré-sessão na ausência de sessão válida e reutiliza uma sessão válida. |
| `POST /api/identity/register` | Nome não vazio, e-mail válido, senha não vazia e CSRF. Campos extras proibidos | 201 com mensagem de confirmação em `detail`. A interface leva ao login conservando apenas o destino validado. A conta recém-criada ainda precisa autenticar-se. Entrada inválida 422, e-mail em uso 409, CSRF inválido 403. |
| `POST /api/identity/login` | E-mail, senha e CSRF | 200 com `{user: {name, role}}` e cookie renovado. A interface leva ao destino de evento validado ou a `/account` na ausência de destino válido. Credencial inválida 401 com mensagem genérica. |
| `GET /api/identity/account` | Sessão válida | 200 com `{user: {name, role}, csrf}`. Sessão inválida ou ausente recebe 401. |
| `GET /api/identity/organizer` | Sessão de organizador | 200 com `{user: {name, role}, csrf}`. Participante recebe 403. Sessão ausente ou inválida recebe 401. |
| `POST /api/identity/logout` | Sessão válida e CSRF correto | 204, revoga a sessão e expira cookie. A interface retorna à vitrine. Falta de sessão recebe 401. CSRF inválido recebe 403. |

O parâmetro `next` nas rotas da SPA `/login` e `/register` conserva a navegação para um único caminho `/events/{event_id}`, onde `event_id` tem formato UUID válido. Ao abrir um detalhe sem sessão, a interface gera esse parâmetro em uma URL relativa ao login. A interface valida novamente o destino ao montar links, após o cadastro e após o login. Rejeita outra origem, endereço absoluto ou iniciado por duas barras, barras invertidas, segmentos de travessia, separadores codificados, caracteres extras, parâmetros e fragmentos dentro do destino. Um destino inválido não é propagado e o login concluído abre `/account`. Login comum continua abrindo `/account`. O destino é informação de navegação da SPA e não é enviado às APIs de identidade. O controle de autorização permanece no Backend.

Os erros de identidade usam `detail` sem repetir o segredo da requisição. `Principal(user_id, role)` fornece identificador imutável e papel lido do servidor. F02 consome ambos em X01. F03 usa `user_id` para compras privadas em X02. F05 confere acesso em X06. F04 fornece a chave de parceiro.

## 6. Modelo de dados

`users(id UUID, name, email_normalized UNIQUE, password_hash, role)` restringe papel a `participant` e `organizer`. Cadastro normaliza e-mail com trim e comparação sem distinção de caixa. Hash de senha com Argon2id e salt individual. Violação de unicidade, inclusive sob concorrência, produz rollback e 409. A seed garante A, B e P sem trocar IDs ou senhas já persistidas. `sessions(token_digest UNIQUE, user_id FK, expires_at, revoked_at)` usa instantes UTC, token aleatório de alta entropia e cookie HttpOnly, SameSite=Lax, Path=/ e Secure sob HTTPS. Pré-sessões suportam CSRF antes do login sem conceder papel. Não persistir token de sessão em claro.

## 7. Estratégia de testes

Usar pytest com fixtures sintéticas e PostgreSQL isolado para API, restrições de integridade e revogação. Combinar as verificações do frontend com navegador real para a vitrine, os formulários, a navegação direta e a recusa de acesso, e HTTP real pela origem publicada para o contrato JSON. Incluir colisão de e-mail concorrente, expiração, CSRF ausente e reutilização de cookie após saída. O ensaio externo parte de clone e volume limpos. Os itens referentes a pagamentos e API exigem os respectivos consumidores integrados; permanecem obrigatórios no fechamento.

| Critério | Teste | Evidência esperada |
| --- | --- | --- |
| F01-AC01 | Partir de clone limpo sem volume prévio, executar `./project up` e autenticar A, B e P em três sessões de navegador isoladas conforme README | A SPA abre, a API responde na mesma origem e cada conta exibe sua identidade com dois organizadores distintos e um participante |
| F01-AC02 | Executar `./project gates` e `./project down`, inspecionar portas e contêineres, subir de novo e contar contas da seed por e-mail | Gates de frontend e backend retornam zero com testes executados, a porta fica livre e os três identificadores persistem uma vez cada |
| F01-AC03 | Cadastrar pessoa sintética, autenticar, abrir sua conta, sair, reapresentar o cookie anterior e tentar abrir conta e gestão | Antes da saída a conta mostra a identidade correta. Depois a API responde 401 e a interface encaminha ambas as páginas protegidas ao login |
| F01-SEC01 | Cadastrar pelo formulário e repetir o envio incluindo `role=organizer`. Tentar abrir a área de organizadores com o participante válido | Campo extra é recusado com 422, nenhuma conta privilegiada é criada e a API responde 403 ao participante. A interface exibe a recusa sem dados de gestão |
| F01-SEC02 | Tentar senha incorreta, cookie aleatório e cookie revogado. Inspecionar corpo de erro e logs procurando a senha e o valor de cookie usados, sem copiá-los | Nenhuma identidade autenticada. Zero correspondências nos diagnósticos e mensagens públicas |
| F01-SEC03 | Em sessões de navegador isoladas, autenticar com `next` válido, ausente, absoluto de origem fictícia, iniciado por duas barras, com travessia de caminho ou UUID inválido. Repetir pelo cadastro e incluir tentativa de credencial inválida | Somente destino de evento válido é preservado do cadastro ao login e aberto após autenticação. Demais casos conservam a origem e abrem a conta após login válido. Credencial recusada não inicia sessão nem abre o destino. Cadastro isolado não autentica |
| NFR01-AC01 | Em clone com nome de projeto Compose exclusivo e volume vazio, executar um comando de subida, inspecionar a sequência de inicialização e conferir portas publicadas | O bootstrap termina antes de backend e frontend. Só o frontend publica porta. Vitrine e três logins disponíveis sem migração ou seed manual |
| NFR01-AC02 | Subir, cadastrar uma pessoa, parar, subir, comparar IDs e contagens das contas da seed e autenticar a pessoa cadastrada | A segunda execução conserva a conta criada e cada conta inicial tem uma única linha com o mesmo ID |
| NFR01-AC03 | Antes de parar, registrar portas publicadas do projeto. Após `./project down`, sondá-las e filtrar `docker ps` pela etiqueta do projeto | Todas recusam conexão e a lista de containers ativos desse projeto fica vazia |
| NFR01-AC04 | Em clone da revisão integrada de main executar `./project gates` e observar as etapas de frontend e backend | Build e verificações do frontend, lint, formato e testes automatizados do backend terminam com código zero |
| NFR01-AC05 | Após integrar F03, iniciar com parâmetros padrão sem segredos externos, comprar na vitrine com final 0001 e recarregar Meus ingressos | Compra registra pendente e confirma em até cinco segundos pelo simulador local |
| NFR03-AC01 | Conferir seed, amostras, README e configuração distribuída, incluindo a chave fictícia após F04 | Apenas as três identidades sintéticas e o material de demonstração explicitamente identificado aparecem |
| NFR03-AC02 | Inspecionar o formulário de cadastro e, após F04, comprar com e-mail e cartão sintéticos e comparar chaves de resposta com o contrato da rota | Cadastro solicita nome, e-mail e senha. A resposta parceira de sucesso contém exclusivamente ticketId, code e status |
| NFR03-AC03 | Após F03/F04, enviar números sintéticos únicos em compras aprovadas, recusadas e malformadas. Buscar o valor completo nas respostas, histórico, colunas persistidas e diagnósticos do ambiente isolado | Zero ocorrências integrais nos quatro destinos. Registrar apenas contagens por destino |
| NFR03-AC04 | Revisar o conjunto de arquivos da revisão e amostras de evidência antes de divulgar | Somente resultados sanitizados, com identificadores fictícios e sem corpos, segredos ou registros brutos |
