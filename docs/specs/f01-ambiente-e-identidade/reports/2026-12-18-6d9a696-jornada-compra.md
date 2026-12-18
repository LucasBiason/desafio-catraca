# F01 — avaliação da jornada de compra

**Data da execução** 18/12/2026 · **Revisão Git** `6d9a696987d296273ac6568fe3a95900a88db1f3`

**Resultado** Aprovado o novo item E2E-F01-15 (F01-SEC03). Os outros 14 itens P0D do contrato permaneceram sem reavaliação individual nesta execução. O aceite humano permanece pendente.

**Avaliação** Codex, modelo GPT-6.2 Astra, com a skill `sdd-evaluate`. Checkout detached limpo, PostgreSQL exclusivo e navegador Chromium. Os comandos `./project config`, `./project gates`, `./project down` e `./project e2e` retornaram zero. Os gates passaram com 42 testes de backend, sete de frontend, três do agente e build. Os quatro cenários Playwright passaram em 28,9 s.

**Contrato** [Critérios da feature](../contract.md), SHA-256 `550d4f9ef7938aa489115187843b5944fa6709c733102ee1ace363f8b31708d8`.

## E2E-F01-15 · F01-SEC03

Uma pessoa sem sessão selecionou um evento, abriu o cadastro pelo login e conservou o UUID ao passar por cadastro e login. Imediatamente após o cadastro, a consulta de sessão retornou usuário nulo. Após autenticar, o navegador abriu o detalhe selecionado. Outra sessão, com uma conta existente, enviou primeiro uma senha incorreta. A página exibiu erro, conservou o destino e a consulta de sessão continuou anônima. O login válido levou ao evento.

Em dez contextos independentes, o navegador recebeu um destino ausente ou inválido. Os casos abrangeram URL absoluta, duas barras iniciais, barra invertida, travessia literal e codificada, parâmetros, fragmento, UUID inválido e caminho inteiro codificado. Em todos, o cadastro estava vinculado à rota local sem destino e o login válido abriu a conta na mesma origem. Um cadastro iniciado por URL com destino externo também retornou ao login local, com usuário nulo antes da autenticação.

## Provas externas

Os arquivos abaixo contêm resultados sanitizados. As referências são relativas ao acervo externo de avaliação.

| Referência | SHA-256 |
|---|---|
| `jornada-independente/resultado.json` | `3ca2f3f3f31e4df094753dc2cf97977a456ee459193f0423715e355020766edf` |
| `jornada-independente/gates.txt` | `884879a286070947a0cbd9be11ba3999b374afabc27f89eca368f65ff59d6663` |
| `jornada-independente/playwright.txt` | `360422c4584e293204a25e91a4234818e63a6436ab281f7376d00e0b9bb254ac` |
