# F02 — Eventos e catálogo

Domínio: Eventos | Onda: 2 | Prioridade: 1

Requisitos não funcionais relacionados: NFR03

## Descrição

O organizador acompanha seus eventos em uma tabela administrativa, inicia a criação em um formulário separado e escolhe quando abrir as vendas. Visitantes e parceiros devem encontrar a mesma oferta. A seleção na vitrine conduz ao detalhe do evento escolhido, exigindo autenticação para abri-lo e preservando seu destino durante o login.

## Capacidades

- Depende de: F01 identifica a pessoa conectada e seu papel.
- Fornece: Evento com titular, data, lotação, preço, endereço de gestão e condição de venda para F03, F04 e F05.

## Comportamento esperado

- **Dado** um evento novo com início futuro
- **Quando** o dono salva os dados
- **Então** apenas ele encontra o rascunho na gestão.

- **Dado** um rascunho válido
- **Quando** o dono publica
- **Então** o evento passa a integrar o catálogo.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| F02-AC01 | Criar ou editar (R01) | Nome, início futuro com data e hora, local, lotação inteira ≥ 1 e preço em reais > 0 são obrigatórios | Alternar valores válidos, campos ausentes, data de ontem, lotação fracionária e preço zero. Conferir que uma edição inválida conserva os dados. |
| F02-AC02 | Consultar o catálogo (R02) | O evento nasce em rascunho. Somente publicados e não cancelados aparecem e aceitam compra | Comparar vitrine, listagem de parceiro e tentativa de compra em cada estado. |
| F02-AC03 | Abrir a gestão (R04) | Cada evento tem URL própria que identifica o mesmo evento antes e depois da publicação | Criar dois eventos e reabrir os endereços em sessões do dono. |
| F02-AC04 | Selecionar um evento da vitrine | Cada oferta aponta para o detalhe do mesmo evento. Um visitante é direcionado ao login e pode retornar ao evento. A sessão autenticada vê somente eventos publicados; ausentes, rascunhos e cancelados não oferecem compra. | Comparar duas ofertas, abrir seus detalhes com e sem sessão, recarregar o endereço e verificar estados indisponíveis. |
| F02-AC05 | Gerenciar a lista Meus eventos | A tabela identifica cada evento e mostra data, horário, local, lotação, preço, status e ações de edição ou visualização. O botão Novo evento abre um formulário separado. Ao criar, o novo rascunho tem endereço próprio de gestão e figura na lista. Salvar uma edição válida retorna à lista atualizada. A lista e o formulário ficam restritos ao organizador autenticado. | Criar e editar duas ofertas por seus endereços, conferir colunas, status e ações, criar pelo novo formulário, comparar sessões de organizadores e tentar abrir as páginas como visitante e participante. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F02-SEC01 | Titularidade (R13) | Lista, URL e ações diretas respeitam o dono | Com outro organizador, tentar ler e editar o evento. Conferir dados intactos na conta proprietária. |

## Fora do escopo

Divulgação por e-mail e seleção de assentos.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Dados inválidos | Evento rejeitado | Corrigir e reenviar sem alterar o último estado válido. |
