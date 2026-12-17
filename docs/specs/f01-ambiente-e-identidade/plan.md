# Plano de implementação — F01 — Ambiente e identidade

## Dependências

A fundação aprovada oferece Python 3.13, FastAPI, Docker e pytest. A primeira onda prepara identidade e ambiente para os demais domínios.

Na implementação, adaptar os modelos de serviço ao pacote de domínio e às sessões por cookie. Conferir a separação entre router, controller, validação, persistência e serialização pelo verificador estrutural da diretriz FastAPI e por testes HTTP para cada rota.

## Passos de implementação

### SI01.1 — Subida verificável em clone limpo

- Tipo: infraestrutura
- Depende de: Base Docker e comando de saúde existentes.
- Ações: Acrescentar PostgreSQL e bootstrap idempotente; migrar esquema, popular contas por chave única e esperar sucesso antes da web. SI01.2 usa essa base.
- Testes: Ensaiar subida, falha de bootstrap e repetição. Conferir saúde, login das três contas após SI01.2 e ausência de duplicatas.
- Critérios: F01-AC01, NFR01-AC01, NFR01-AC02, NFR03-AC01.

### SI01.2 — Cadastro, sessão e papéis

- Tipo: comportamento
- Depende de: SI01.1.
- Ações: Implementar cadastro, login, conta, entrada da gestão e logout pelos contratos. Rotacionar e revogar a sessão. Restringir campos e higienizar logs.
- Testes: Rodar pytest dos formulários, perfis, expiração, CSRF e concorrência de cadastro na base de teste.
- Critérios: F01-AC03, F01-SEC01, F01-SEC02, NFR03-AC02.

### SI01.3 — Parada e gates reproduzíveis

- Tipo: comportamento
- Depende de: SI01.1 e SI01.2.
- Ações: Manter volumes, isolar recursos do Compose por projeto e incluir testes de identidade nos gates. Documentar amostras fictícias no README.
- Testes: Rodar ciclo em clone novo e verificar containers, portas, persistência e contagens do pytest.
- Critérios: F01-AC02, NFR01-AC03, NFR01-AC04, NFR03-AC04.

### SI01.4 — Composição com vendas e parceiros

- Tipo: comportamento
- Depende de: Contratos de F03 e F04 integrados; prova final de acesso em F05.
- Ações: Reutilizar a identidade da sessão em X02 e X06. Homologar o simulador padrão e a minimização de dados em ambos os canais.
- Testes: Comprar, recarregar, comparar resposta parceira e procurar o valor de controle sintético nos quatro destinos.
- Critérios: NFR01-AC05, NFR03-AC02, NFR03-AC03, NFR03-AC04.
