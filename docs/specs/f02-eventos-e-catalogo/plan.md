# Plano de implementação — F02 — Eventos e catálogo

## Dependências

A implementação depende da F01. A candidata usa o contrato de identidade proposto; a onda 2 entrega o catálogo antes da entrada das vendas.

Na implementação, adaptar os modelos de serviço ao pacote de domínio e às sessões por cookie. Conferir a separação entre router, controller, validação, persistência e serialização pelo verificador estrutural da diretriz FastAPI e por testes HTTP para cada rota.

## Passos de implementação

### SI02.1 — Evento em rascunho com titular

- Tipo: comportamento
- Depende de: Identidade e bootstrap da F01 disponíveis antes de implementar.
- Ações: Migrar a tabela de eventos, validar e persistir a criação e a edição com rollback, renderizar o endereço estável do dono. Organizar a lista de gestão como tabela e abrir a criação pelo botão Novo evento na rota separada, usando os contratos existentes da API.
- Testes: Testar todos os campos ausentes e fronteiras numéricas e temporais em criação e edição. Reabrir dois endereços independentes. Conferir colunas, estados, ações e retorno automático à lista atualizada após editar, além de proteção da lista e do formulário sem sessão ou com papel inadequado.
- Critérios: F02-AC01, F02-AC03, F02-AC05.

### SI02.2 — Publicação, catálogo e autorização

- Tipo: comportamento
- Depende de: SI02.1.
- Ações: Expor projeção pública e verificar papel e titular no serviço de gestão. Acrescentar os links da vitrine e a rota SPA de detalhe autenticado. Consultar o catálogo existente, localizar o evento pelo ID e direcionar visitante ao login com o retorno validado.
- Testes: Executar X01 com sessões isoladas e comparar gestão e vitrine antes/depois da publicação; incluir CSRF inválido e tentativa de leitura direta. Conferir dois detalhes de eventos, retorno após autenticação, recarga e ID indisponível.
- Critérios: F02-AC02, F02-AC04, F02-SEC01, NFR03-AC01, NFR03-AC04.

### SI02.3 — Composição de estados e privacidade

- Tipo: comportamento
- Depende de: F03, F04 e F05 integradas sobre SI02.2.
- Ações: Ligar a guarda transacional de edição, reusar a mesma elegibilidade nas vendas e expor os efeitos do cancelamento. Validar a amostra de publicação.
- Testes: Executar X03, X04 e X07 e o ensaio integrado de proteção de dados. Conferir bloqueio de edição e disponibilidade consistente nos dois canais.
- Critérios: F02-AC01, F02-AC02, F02-AC03, NFR03-AC01, NFR03-AC02, NFR03-AC03, NFR03-AC04.
