# NFR01 — Ambiente reproduzível

Applies to: F01, F02, F03, F04, F05

## Descrição

A homologação parte de Linux ou macOS com Git, Docker e Node.js LTS disponíveis. O runtime Python roda em container. No Windows, o desenvolvimento usa WSL.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| NFR01-AC01 | Clone limpo | Um comando inicia aplicação e popula contas sem preparação manual | Abrir a vitrine e autenticar cada identidade da seed. |
| NFR01-AC02 | Segunda subida | Seed pode rodar novamente sem erro ou contas duplicadas | Repetir o ciclo e conferir os mesmos acessos. |
| NFR01-AC03 | Parada | Nenhuma porta aberta pela subida responde e nenhum container da aplicação permanece ativo | Testar as portas e inspecionar docker ps. |
| NFR01-AC04 | Gates na main | Um comando executa as verificações e os testes automatizados com sucesso | Conferir o resultado e a execução dos testes. |
| NFR01-AC05 | Configuração padrão | Pagamento simulado funciona sem segredos externos | Fazer compra com cartão fictício e observar o resultado. |

## Método de medição

Registrar revisão, comandos, códigos de saída e resultados sanitizados em cada homologação. O ciclo de ponta a ponta inclui os passos 1 e 17 do índice.
