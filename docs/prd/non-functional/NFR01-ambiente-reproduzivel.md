# NFR01 — Ambiente reproduzível

Applies to: F01, F02, F03, F04, F05

## Descrição

A homologação parte de Linux ou macOS com Git e Docker Compose. O build React e o runtime Python executam nas imagens do projeto. `./project up`, `./project down` e `./project gates` oferecem a interface de trabalho do cluster. A operação individual usa o Makefile de cada microsserviço. No Windows, o desenvolvimento usa WSL.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| NFR01-AC01 | Clone limpo | Um comando espera o banco, aplica migrações e seed uma vez e sobe backend e frontend. Apenas o frontend publica porta local. | Verificar ordem e estado dos serviços, abrir a vitrine e autenticar cada identidade da seed por meio da API na mesma origem. |
| NFR01-AC02 | Segunda subida | Seed pode rodar novamente sem erro ou contas duplicadas | Repetir o ciclo e conferir os mesmos acessos. |
| NFR01-AC03 | Parada | Nenhuma porta aberta pela subida responde e nenhum container da aplicação permanece ativo | Testar as portas e inspecionar docker ps. |
| NFR01-AC04 | Gates na main | Um comando executa as verificações do frontend e do backend e a suíte automatizada prevista pelo projeto | Conferir as duas etapas e seus códigos de saída. |
| NFR01-AC05 | Configuração padrão | Pagamento simulado funciona sem segredos externos | Fazer compra com cartão fictício e observar o resultado. |

## Método de medição

Registrar revisão, comandos, códigos de saída e resultados sanitizados em cada homologação. O ciclo de ponta a ponta inclui os passos 1 e 17 do índice.
