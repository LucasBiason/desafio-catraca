# Plano de implementação — F01 — Ambiente e identidade

## Dependências

A primeira onda entrega o ambiente e a identidade para os demais domínios. O frontend React, o backend FastAPI, o banco e o bootstrap têm serviços próprios no Compose. O comando `./project` opera a composição geral e cada microsserviço tem comandos e arquivos de infraestrutura próprios.

Na implementação, adaptar os modelos de serviço ao pacote de domínio e às sessões por cookie. Conferir a separação entre router, controller, validação, persistência e serialização pelo verificador estrutural da diretriz FastAPI e por testes HTTP para cada rota.

## Passos de implementação

### SI01.1 — Subida verificável em clone limpo

- Tipo: infraestrutura
- Depende de: Base Docker e comando de saúde existentes.
- Ações: Configurar a composição geral em infra/, o executável ./project e o entrypoint POSIX do Backend com os modos prod, initialize e gates. Configurar a operação local dos microsserviços. Esperar a saúde TCP do PostgreSQL, migrar esquema e popular contas por chave única no bootstrap. Subir backend após conclusão do bootstrap e frontend após a saúde do backend. SI01.2 usa essa base.
- Testes: Verificar sintaxe, configuração Compose, imagens, subida com volume vazio, falha de bootstrap e repetição. Confirmar que só o frontend publica porta e que os três logins funcionam após SI01.2.
- Critérios: F01-AC01, NFR01-AC01, NFR01-AC02, NFR03-AC01.

### SI01.2 — Cadastro, sessão e papéis

- Tipo: comportamento
- Depende de: SI01.1.
- Ações: Expor cadastro, login, conta, entrada da gestão e logout como API JSON. Implementar as páginas em React com tokens e componentes no padrão Synapse UI. Encaminhar a API por caminho relativo da mesma origem. Rotacionar e revogar sessão no backend, restringir campos e higienizar logs. Validar `next` na SPA e conservar exclusivamente o destino interno de evento durante cadastro e login.
- Testes: Rodar pytest de API, papéis, expiração, CSRF e cadastro concorrente. Usar navegador real para cadastro, login, logout, proteção de rota, recusa de gestão, navegação por teclado e feedback de erro. Exercitar retornos seguros, inválidos e sem destino. Confirmar que cadastrar uma conta exige login posterior.
- Critérios: F01-AC03, F01-SEC01, F01-SEC02, F01-SEC03, NFR03-AC02.

### SI01.3 — Parada e gates reproduzíveis

- Tipo: comportamento
- Depende de: SI01.1 e SI01.2.
- Ações: Manter volumes, isolar recursos do Compose por projeto e incluir validações do frontend e testes de identidade do backend nos gates. Documentar os atalhos Make, a execução equivalente por `./project` e as contas fictícias no README.
- Testes: Rodar o ciclo por Make em clone novo e a subida equivalente por `./project`. Verificar etapas dos gates, contêineres, portas, persistência e contagens do pytest.
- Critérios: F01-AC02, NFR01-AC03, NFR01-AC04, NFR03-AC04.

### SI01.4 — Composição com vendas e parceiros

- Tipo: comportamento
- Depende de: Contratos de F03 e F04 integrados; prova final de acesso em F05.
- Ações: Reutilizar a identidade da sessão em X02 e X06. Homologar o simulador padrão e a minimização de dados em ambos os canais.
- Testes: Comprar, recarregar, comparar resposta parceira e procurar o valor de controle sintético nos quatro destinos.
- Critérios: NFR01-AC05, NFR03-AC02, NFR03-AC03, NFR03-AC04.
