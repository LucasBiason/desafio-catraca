# Arquitetura da Catraca

> Escopo: fundação, vendas, simulação de pagamentos, integração de parceiros e gestão.
>
> Fontes: [PRD](../prd/index.md), [F01 — Ambiente e identidade](../specs/f01-ambiente-e-identidade/spec.md) e [F03 — Vagas, compras e ingressos](../specs/f03-compras-e-ingressos/spec.md).

## 1. Objetivo e limites

A Catraca reúne catálogo, compras, histórico e operações do organizador. O frontend atende a navegação e o backend decide autorização e transações. O Agente simula pagamentos. Parceiros acessam as projeções de evento e ingresso por API autenticada.

## 2. Arquitetura geral

```mermaid
C4Container
    title Serviços da Catraca na F01 e na F03
    Person(browser, "Visitante ou pessoa autenticada")
    System_Ext(partner, "Parceiro", "Cliente da API de vendas")
    System_Boundary(catraca, "Catraca no Docker Compose") {
        Container(frontend, "Frontend · F01", "React e Nginx", "Renderiza páginas e encaminha a API")
        Container(backend, "Backend · F01", "Python e FastAPI", "Valida identidade, acesso e transações")
        Container(bootstrap, "Bootstrap · F01", "Python e Alembic", "Aplica migrações e prepara a seed")
        ContainerDb(db, "Banco · F01", "PostgreSQL", "Persiste os dados do Backend")
        Container(agent, "Agente · F03", "Processo assíncrono", "Simula pagamento a partir de trabalhos devidos")
    }
    Rel(browser, frontend, "Navega e envia formulários", "HTTP em loopback")
    Rel(partner, frontend, "Consulta eventos e vende ingressos", "HTTP, chave de API")
    Rel(frontend, backend, "Consome a API pela mesma origem", "HTTP interno")
    Rel(backend, db, "Consulta e grava dados do domínio", "SQL na rede de dados")
    Rel(bootstrap, db, "Prepara esquema e contas de demonstração", "SQL na rede de dados")
    Rel(agent, backend, "Consulta trabalhos e devolve resultados", "HTTP na rede privada")
```

O primeiro comando de subida aguarda a saúde TCP do banco, executa o bootstrap, inicia o Backend e espera sua saúde antes de iniciar o Frontend. Em F03, o Agente passa a integrar a composição como processo independente após o Backend ficar disponível.

## 3. Componentes e responsabilidades

| Componente | Responsabilidade | Fronteira e dependências |
| --- | --- | --- |
| Frontend | SPA React com TypeScript, Vite, Tailwind CSS e padrões do Synapse UI. Nginx entrega o build e encaminha a API. | Publica apenas a porta web em loopback e chama o Backend por HTTP interno. |
| Backend | Resolve identidade, valida entradas e mantém o estado de eventos, ingressos e trabalhos. | Possui a rede do banco e a interface privada de pagamentos. |
| Bootstrap | Migra o esquema e popula dados sintéticos antes da API. | Usa a rede do banco e termina após a preparação. |
| PostgreSQL | Guarda os dados sob controle do Backend. | Escuta na rede de dados. |
| Agente | Consulta trabalhos, aplica a política determinística de simulação e envia o resultado. | Imagem própria, rede privada com o Backend e credencial exclusiva para o contrato de serviço. |

## 4. Fluxos de requisições e dados

O frontend envia chamadas pela origem do Nginx. A API resolve a identidade e devolve projeções conforme o papel. Em F03, uma compra aceita persiste ingresso pendente e trabalho na mesma transação. O Agente encontra o trabalho no vencimento, simula o resultado e chama a interface privada. O Backend aplica a transição sob bloqueio na ordem evento → ingresso → trabalho. Entregas repetidas ou tardias após cancelamento preservam os estados já gravados.

## 5. Modelo de dados conceitual

Uma conta pode ter zero ou mais sessões. Um organizador é dono dos seus eventos. Um evento contém zero ou mais ingressos. Cada compra pendente origina um trabalho de pagamento com vínculo único ao ingresso. O Backend resolve o trabalho e atualiza o estado do ingresso em uma única transação.

## 6. Interfaces e integrações

A [spec de F01](../specs/f01-ambiente-e-identidade/spec.md#5-contratos-de-interface) define páginas, sessão e API de identidade. A [spec de F03](../specs/f03-compras-e-ingressos/spec.md#5-contratos-de-interface) define o contrato privado de trabalhos e resultados. A [spec de F04](../specs/f04-api-de-parceiros/spec.md#5-contratos-de-interface) mantém o contrato público de parceiros a partir da onda correspondente.

A gestão usa uma URL estável, com edição, publicação, consulta dos seis indicadores, registro de entrada e cancelamento. A política de check-in verifica o código e o estado do evento antes de aceitar a entrada. O [contrato de gestão](../specs/f05-operacao-do-organizador/contract.md) descreve essas operações e seus limites.

## 7. Escala e disponibilidade

A proteção da última vaga serializa operações concorrentes sobre o mesmo evento. Eventos diferentes usam bloqueios independentes. A persistência dos trabalhos permite retomar o processamento após reiniciar o Agente. As janelas de pagamento e os ensaios de concorrência seguem o [NFR02](../prd/non-functional/NFR02-integridade-e-tempos.md).

## 8. Segurança e privacidade

A API mantém a autorização no servidor e vincula CSRF à sessão. O Frontend concentra a publicação em loopback. O Agente se conecta apenas à rede privada de pagamentos, com acesso ao contrato de serviço e sem credencial de banco. O contrato transporta apenas o identificador do trabalho, perfil derivado, vencimento e resultado. O Backend descarta o cartão após classificar a simulação em memória.

## 9. Operação

O [executável de projeto](../../project) opera o [Compose do cluster](../../infra/compose.yaml). Use `./project up` para iniciar, `./project ps` e `./project logs` para inspecionar, `./project gates` para verificar e `./project down` para encerrar. Cada serviço em `services/` possui Dockerfile, Compose, Makefile, entrypoint e testes locais. O comando `./project e2e` executa as jornadas Playwright de `tests/e2e/` em um cluster descartável. O [entrypoint do Backend](../../services/backend/entrypoint.sh) diferencia servidor, inicialização e verificações. Os entrypoints do [Frontend](../../services/frontend/entrypoint.sh) e do [Agente](../../services/payment_agent/entrypoint.sh) executam seus respectivos modos. Os diagnósticos de pagamentos devem permitir reconciliar identificador de trabalho, estado, tentativa e horário sem guardar número de cartão.

## 10. Decisões e validação

A divisão Backend–Agente foi definida para manter eventos, ingressos e suas transições sob autoridade única. Os critérios de isolamento, tempo e idempotência estão no [contrato F03](../specs/f03-compras-e-ingressos/contract.md). A evidência dessa integração será produzida em F03.
