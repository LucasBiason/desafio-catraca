# F01 — Ambiente e identidade

Domínio: Fundação | Onda: 1 | Prioridade: 1

Requisitos não funcionais relacionados: NFR01, NFR03

## Descrição

Quem homologa precisa iniciar o produto sem preparar contas à mão. Quem visita a vitrine pode criar uma conta para comprar e consultar seus ingressos. Ao selecionar um evento, o visitante conserva o destino da compra durante o cadastro e a autenticação.

## Capacidades

- Depende de: Nenhuma feature. A base usa frontend React com padrões do Synapse UI, backend Python/FastAPI e banco PostgreSQL em serviços Docker Compose. O comando `./project` padroniza a operação integrada e os entrypoints dos microsserviços controlam a inicialização e as verificações.
- Fornece: Dois organizadores e um participante fictícios, cadastro de participante, entrada, saída e identidade para F02, F03 e F05. O frontend apresenta essas jornadas e consome a API na mesma origem.

## Comportamento esperado

- **Dado** um clone vazio de dados locais
- **Quando** a pessoa executa o comando de subida
- **Então** as três contas já permitem entrar.

- **Dado** um visitante cadastrado
- **Quando** ele entra e depois encerra a sessão
- **Então** volta a navegar como visitante.

## Critérios de aceite

| ID | Condição | Resultado esperado | Como verificar |
| --- | --- | --- | --- |
| F01-AC01 | Primeira subida | Frontend, backend e seed disponíveis com um único comando | Abrir a vitrine React, entrar separadamente com as três contas do README e conferir a resposta da API pelo frontend. |
| F01-AC02 | Ambiente em uso | Gates verificam frontend e backend e incluem testes automatizados. A parada libera a porta e encerra os contêineres do projeto. Nova subida recupera a seed sem duplicações. | Executar gates, parada e nova subida, repetir logins e conferir contas. |
| F01-AC03 | Cadastro com nome, e-mail e senha | Participante entra, sai e perde acesso autenticado após sair (R13) | Criar conta, autenticar, encerrar sessão e tentar abrir a gestão. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F01-SEC01 | Papéis | Cadastro público cria apenas participante | Tentar obter acesso de organizador com a conta recém-criada. |
| F01-SEC02 | Autenticação | Senha incorreta ou sessão inválida não autentica. Respostas e logs não expõem senhas nem identificadores de sessão reutilizáveis em texto de diagnóstico. | Tentar entrar com senha errada e acessar área protegida com sessão inválida. Inspecionar mensagens e logs com valores de teste. |
| F01-SEC03 | Navegação após autenticação | O retorno informado pelo visitante aceita exclusivamente o endereço interno de um evento com UUID válido. Destino inválido ou ausente leva à conta. O cadastro conserva o destino permitido e exige login posterior. | Exercitar destinos internos válidos, externos, relativos a outra origem, travessia de caminhos e formatos inválidos durante cadastro e login. Conferir a origem e o endereço após autenticar. |

## Fora do escopo

Provisionamento público de organizadores e identidade externa.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Login recusado | Sessão protegida indisponível | Permitir nova tentativa com dados válidos. |
