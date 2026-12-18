# NFR03 — Proteção de dados

Applies to: F01, F02, F03, F04, F05

## Descrição

A homologação é reproduzível com identidades e cartões fictícios. As evidências precisam demonstrar o resultado sem expor dados pessoais ou segredos.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| NFR03-AC01 | Preparação da seed e do README | Somente contas e chave de demonstração são distribuídas | Revisar amostras e configuração antes da entrega. |
| NFR03-AC02 | Cadastro e compra | Cadastro pede nome, e-mail e senha. A API recebe e-mail e cartão para comprar e retorna somente os campos do contrato. | Inspecionar formulários e respostas nos dois canais. |
| NFR03-AC03 | Cartão fictício reconhecível | O número integral não aparece em respostas de compra, histórico, persistência ou logs | Exercitar aprovação, recusa e corpo inválido e procurar o valor usado. |
| NFR03-AC04 | Publicação de evidência | Nenhum segredo real ou log bruto integra os artefatos | Inspecionar a evidência sanitizada e o conjunto de arquivos destinados à publicação. |

## Método de medição

Executar os casos positivos e negativos com identidades sintéticas distintas. Verificar também leitura por URL e operações sob identidade alheia. Anotar o efeito e a revisão testada sem copiar o dado sensível.
