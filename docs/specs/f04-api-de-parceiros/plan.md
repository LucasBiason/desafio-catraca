# Plano de implementação — F04 — API de parceiros

## Dependências

HTTP real na branch para as três rotas; navegador para a vitrine; serviços de F03 para preparar cancelamento e conferir métricas enquanto F05 está em paralelo. A implementação depende da aprovação dos contratos anteriores e da integração da base. Para demonstrar a onda paralela, guardar as referências dos dois PRs e conferir a sobreposição dos períodos de trabalho.

## Passos de implementação

### SI04.1 — Autenticar e expor o catálogo

- Tipo: comportamento
- Depende de: Contratos de F02 e F03 integrados.
- Ações: Instalar autenticação de prefixo e projetar lista, preço e disponibilidade. Documentar apenas a chave fictícia.
- Testes: Cruzar estados no X04 e negar as três rotas antes de ler JSON.
- Critérios: F04-AC01 F04-AC02 F04-SEC01 NFR03-AC01

### SI04.2 — Emitir e consultar ingressos

- Tipo: comportamento
- Depende de: SI04.1.
- Ações: Adaptar o corpo, a precedência de falhas e as projeções do serviço comum. Preservar o estado inicial na resposta.
- Testes: Aplicar X05, testar estados, consentir apenas os campos contratados e medir o simulador.
- Critérios: F04-AC03 F04-AC04 NFR02-AC03 NFR02-AC04 NFR03-AC02 NFR03-AC03

### SI04.3 — Medir disputa e reconciliar canais

- Tipo: comportamento
- Depende de: SI04.2.
- Ações: Preparar a barreira de disparo, eventos independentes e coleta sanitizada. Repetir contra a revisão composta após os merges.
- Testes: Comparar as duas distribuições 5/25 e disputar a última vaga pela vitrine e API.
- Critérios: F04-AC05 NFR02-AC01 NFR02-AC02 NFR03-AC04
