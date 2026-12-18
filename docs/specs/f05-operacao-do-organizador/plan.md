# Plano de implementação — F05 — Operação do organizador

## Dependências

Navegador real para o dono e sessões independentes para as recusas; F03 prepara compras de canal parceiro na branch, inclusive contendas e grupos do simulador. Comparações que exigem a API HTTP de F04 repetem-se em main. A implementação depende da aprovação dos contratos anteriores e da integração da base. Para demonstrar a onda paralela, guardar as referências dos dois PRs e conferir a sobreposição dos períodos de trabalho.

## Passos de implementação

### SI05.1 — Compor a página de gestão autorizada

- Tipo: comportamento
- Depende de: F01, F02 e F03 integradas na base comum.
- Ações: Acrescentar controles no endereço de F02, aplicar guarda de dono e validação CSRF em cada mutação.
- Testes: Executar X06 e abrir a URL diretamente sob quatro identidades.
- Critérios: F05-AC04 F05-AC05 F05-SEC01 NFR03-AC01 NFR03-AC02

### SI05.2 — Registrar a primeira entrada e reconciliar o painel

- Tipo: comportamento
- Depende de: SI05.1.
- Ações: Conectar a política ordenada R10 ao serviço atômico e projetar as seis métricas com preço histórico.
- Testes: Testar repetição concorrente do código, precedência e o total de R$ 350 com dois preços.
- Critérios: F05-AC01 F05-AC03 NFR02-AC01 NFR02-AC02

### SI05.3 — Encerrar o evento e conferir o retorno tardio

- Tipo: comportamento
- Depende de: SI05.2.
- Ações: Conectar cancelamento definitivo e recarregar a página com snapshot posterior. Preparar os cenários intercanal da main.
- Testes: Executar X07 e X08; medir transições e dados após 45 s. No X09 cruzar a leitura com API e as duas rajadas.
- Critérios: F05-AC02 NFR02-AC03 NFR02-AC04 NFR03-AC03 NFR03-AC04
