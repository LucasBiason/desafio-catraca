# Backend da Catraca

API Python/FastAPI responsável por identidade, eventos, compras, ingressos e operação do organizador. O PostgreSQL guarda o estado de negócio. Migrações e dados fictícios iniciais são preparados pelo serviço de bootstrap.

## Executar o serviço

Com Docker Compose e Make, na pasta do backend:

```sh
make config
make up
make gates
make down
```

O backend independente responde em `http://127.0.0.1:8000`, com saúde em `/healthz` e contrato REST em `/openapi.json`. As verificações usam um banco temporário exclusivo. A parada conserva o volume de dados.

`BACKEND_PORT` altera a porta publicada. Para conectar um serviço de outro projeto Compose ao backend, configure `BACKEND_BIND_ADDRESS` explicitamente com o endereço de rede local que esse serviço consegue alcançar. O padrão publica somente em loopback. `PAYMENT_SERVICE_TOKEN` deve coincidir com a credencial do agente de pagamentos quando ele participar da execução.
