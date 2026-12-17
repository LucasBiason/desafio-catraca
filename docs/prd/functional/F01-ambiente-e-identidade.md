# F01 — Ambiente e identidade

Domínio: Fundação | Onda: 1 | Prioridade: 1

Requisitos não funcionais relacionados: NFR01, NFR03

## Descrição

Quem homologa precisa iniciar o produto sem preparar contas à mão. Quem visita a vitrine pode criar uma conta para comprar e consultar seus ingressos.

## Capacidades

- Depende de: Nenhuma feature. A base em Python e FastAPI já dispõe de Docker, verificação de saúde e comandos de ambiente.
- Fornece: Dois organizadores e um participante fictícios, cadastro de participante, entrada, saída e identidade para F02, F03 e F05.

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
| F01-AC01 | Primeira subida | Produto e seed disponíveis com um único comando | Entrar separadamente com as três contas do README. |
| F01-AC02 | Ambiente em uso | Gates incluem testes automatizados. A parada libera as portas e encerra os containers do projeto. Nova subida recupera a seed sem duplicações. | Executar gates, parada e nova subida, repetir logins e conferir contas. |
| F01-AC03 | Cadastro com nome, e-mail e senha | Participante entra, sai e perde acesso autenticado após sair (R13) | Criar conta, autenticar, encerrar sessão e tentar abrir a gestão. |

## Segurança

| ID | Dimensão | Critério | Como verificar |
| --- | --- | --- | --- |
| F01-SEC01 | Papéis | Cadastro público cria apenas participante | Tentar obter acesso de organizador com a conta recém-criada. |
| F01-SEC02 | Autenticação | Senha incorreta ou sessão inválida não autentica. Respostas e logs não expõem senhas nem identificadores de sessão reutilizáveis em texto de diagnóstico. | Tentar entrar com senha errada e acessar área protegida com sessão inválida. Inspecionar mensagens e logs com valores de teste. |

## Fora do escopo

Provisionamento público de organizadores e identidade externa.

## Tratamento de erros

| Falha | Resultado observável | Recuperação |
| --- | --- | --- |
| Login recusado | Sessão protegida indisponível | Permitir nova tentativa com dados válidos. |
