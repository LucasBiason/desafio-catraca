<p align="center">
  <img src="branding/banner.svg" alt="Catraca, eventos e ingressos" width="100%">
</p>

# Catraca

A Catraca reúne publicação de eventos, emissão de ingressos e check-in para pequenos organizadores. A primeira fase entrega o ambiente, a vitrine e a gestão de identidade.

**F01 — Ambiente e identidade.** A vitrine permite criar uma conta de participante e entrar. A gestão exige uma conta de organizador.

## Stack

React 19 · TypeScript · Tailwind CSS · Nginx · Python 3.13 · FastAPI · PostgreSQL 16 · Alembic · Docker Compose.

O frontend React usa tokens e componentes no padrão Synapse UI. O Nginx serve a interface e encaminha a API para o backend FastAPI. O backend controla sessões, papéis e dados no PostgreSQL.

## Como rodar

Use Git, Docker com Compose v2 e Make. Execute na raiz do repositório.

```sh
make config
make up
make ps
make gates
make down
```

O endereço local padrão é `http://127.0.0.1:8000/`. Para escolher outro projeto e porta, use o mesmo prefixo em toda a sessão.

```sh
export COMPOSE_PROJECT_NAME=catraca-validacao CATRACA_PORT=18082
make up
make logs SERVICE=backend
```

Em máquinas sem Make, os mesmos comandos estão disponíveis em `./project`. O ambiente de produto sobe com `./project up`, os gates rodam com `./project gates` e a parada usa `./project down`. Node e Python são executados no Docker.

Para trabalhar com duas instâncias ao mesmo tempo, use nomes Compose e portas distintos. Abra cada uma em um perfil de navegador separado para que os cookies de sessão do mesmo host não se sobreponham.

### Contas de demonstração

Abra a vitrine em `http://127.0.0.1:8000/` e selecione **Entrar**. Estas três contas sintéticas usam a senha pública de laboratório `Catraca-Demo-Local!`.

| Conta | E-mail | Papel |
| --- | --- | --- |
| Organização A | a@example.org | Organizador |
| Organização B | b@example.org | Organizador |
| Participante P | p@example.org | Participante |

O Compose espera a conexão TCP do PostgreSQL e executa as migrações e a seed no serviço `bootstrap`. Após sua conclusão, sobe o backend e espera o healthcheck antes de publicar o frontend em loopback. Backend e banco são acessados pelas redes do Compose. `make down` encerra os serviços e conserva o volume de dados. Os gates usam um PostgreSQL temporário separado. As credenciais do Compose são de laboratório.

## Artefatos do projeto

| Caminho | Conteúdo |
| --- | --- |
| [AGENTS.md](AGENTS.md) | Instruções de operação e fluxo de desenvolvimento. |
| [Makefile](Makefile) · [project](project) | Os mesmos comandos de desenvolvimento e homologação. |
| [compose.yaml](compose.yaml) · [entrypoint.sh](entrypoint.sh) | Ciclo de vida dos serviços, preparação do banco e gates. |
| [frontend/](frontend/) | Interface React e configuração do servidor web. |
| [Arquitetura](docs/design/architecture.md) | Divisão de responsabilidades, redes e fluxos entre serviços. |
| [CI](.github/workflows/ci.yml) | Gates e verificação de subida a cada PR ou atualização da `main`. |
| [branding/](branding/) | Identidade visual da Catraca. |

O [PRD](docs/prd/index.md) e as [especificações](docs/specs/) registram os contratos de produto. O clone e os gates dependem somente dos arquivos públicos deste repositório e do Docker.

### API de parceiros

No ambiente de demonstração, envie o cabeçalho `X-Api-Key: catraca-parceiro-demo`. O backend também aceita a variável de ambiente `PARTNER_API_KEY` para configurar a chave. A autenticação vale para as três operações.

| Operação | Resultado |
| --- | --- |
| `GET /api/partner/events` | Eventos publicados, preço em centavos e vagas disponíveis. |
| `POST /api/partner/events/{eventId}/purchases` | Envie JSON com `buyerEmail` e `cardNumber` (string com 16 dígitos fictícios). O aceite retorna 202 com o ingresso pendente. |
| `GET /api/partner/tickets/{ticketId}` | Consulte o estado do pagamento e o indicador histórico de check-in. |

Para listar ofertas locais, execute `curl -H 'X-Api-Key: catraca-parceiro-demo' http://127.0.0.1:8000/api/partner/events`. Cada POST aceito cria um novo ingresso.
