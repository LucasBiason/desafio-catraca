# F02 — retorno à listagem após editar

**Data da avaliação** 18/12/2026 · **Revisão Git** `e9012d1fad7a2341f5647b62e9c12847b5549782`

**Avaliação independente** Codex multi-agent em sessão separada da implementação. O identificador específico do modelo não estava exposto nessa sessão. Checkout limpo e ambiente Docker isolado com dados fictícios. O item E2E-F02-13 passou. Os demais 12 itens do contrato aguardam reavaliação individual na revisão final. Aceite humano integral pendente.

**Contrato** [Critérios da F02](../contract.md), SHA-256 `ff4fc41bb6f4ff6d756e516fd7cb97b0de3cee244090047e2e228e5c7d16d999`.

`./project config`, `./project e2e` e `./project gates` retornaram zero. Foram aprovados cinco cenários Playwright, 42 testes de backend, sete de frontend, três do agente, lint e build. O ensaio suplementar independente passou 3/3.

- Uma edição de data inválida retornou HTTP 422 e exibiu a mensagem correspondente no formulário do mesmo evento. Os valores originais persistiram após recarga e consulta pelo backend.
- Uma edição válida retornou HTTP 200 e navegou automaticamente à tabela. Os valores atualizados foram verificados antes e depois da recarga, pela API e ao reabrir o mesmo UUID.
- A publicação preservou a navegação ao detalhe do evento.

## Provas externas

| Arquivo | SHA-256 |
|---|---|
| `e2e.log` | `c95054a7ce6cf582783d1c156e5b60f63394e41ae1080a29ab882515b9497f30` |
| `gates.log` | `30399be2edcec111c369b8260c69967e860b30631de3876d0c9ceec610ea1d07` |
| `supplemental.log` | `61c0235e30b3f44490d24624a18e51f16af558d7facd0ae66bbbb6c35140eef9` |
| `proof/edicao-recusada-dados-originais.png` | `6a3f45449dbce334a6ebcca4606e6841c9697d56b815e64f125f98e3d1ab6ec6` |
| `proof/edicao-recusada-formulario.png` | `12cf57880c9231c2817d88d38c012ab3b7e8ede205777fb679ad16fdf4bdf7a3` |
| `proof/mesmo-uuid-valores-persistidos.png` | `731e2d0f8aa45876e5f03a9266753c9e91e61d37e46043795e765aecb883d471` |
| `proof/retorno-automatico-tabela.png` | `86462ea3f164f718860b3a61145d2e20b79cc854f648488dbd4fe9dc0ff749bf` |
| `proof/tabela-apos-recarga.png` | `86462ea3f164f718860b3a61145d2e20b79cc854f648488dbd4fe9dc0ff749bf` |
