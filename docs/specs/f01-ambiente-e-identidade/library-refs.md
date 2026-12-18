# Referências técnicas — F01 — Ambiente e identidade

| Biblioteca ou ferramenta | Versão | Fonte consultada | Decisão que a fonte sustenta |
| --- | --- | --- | --- |
| Python, FastAPI, Uvicorn e pytest | Python 3.13, FastAPI >=0.115 e <1, Uvicorn >=0.34 e <1, pytest >=8 e <10 | `pyproject.toml`, projeto e grupo de desenvolvimento, 17/12/2026 | Preservar o runtime e o servidor ASGI do projeto e manter os testes sob pytest. |
| Toolkit de microsserviços | 0.1.0 é a versão exemplificada pela diretriz | `.harness/guidelines/fastapi/references/toolkit-contract.md`, contrato de fundação, e `service-templates.md`, dependência confirmada, confrontados com o manifesto em 17/12/2026 | O manifesto do projeto não declara o pacote. Não há origem reproduzível confirmada para seu uso no clone público. A fundação FastAPI está aprovada. A especificação aplica a separação de responsabilidades do guia. Adoção do pacote requer decisão explícita e verificação da distribuição antes de usar seus modelos. |
| Frontend React, TypeScript, Vite e Tailwind CSS | React 19 e Tailwind CSS 4. Versões efetivas no lockfile do frontend. | Manifesto do frontend e padrão de componentes React do Synapse UI | Empregar componentes e tokens semânticos no frontend e construir a SPA em imagem própria. |
| Docker Compose, Make e Nginx | Compose v2 e imagens fixadas nos Dockerfiles | Executável ./project, Compose geral e arquivos de operação dos serviços | Unificar os comandos de ambiente, inicializar o banco em serviço próprio e expor a SPA e a API pela mesma origem local. |
