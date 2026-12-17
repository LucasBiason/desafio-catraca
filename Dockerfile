FROM ghcr.io/astral-sh/uv:0.13.7@sha256:96f40d3904aad8d0bd010539001d36c8e2188b981e1334471a90c4a1d93bb490 AS uv

FROM python:3.13-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3 AS base
COPY --from=uv /uv /usr/local/bin/uv
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    UV_PYTHON_DOWNLOADS=never \
    UV_PROJECT_ENVIRONMENT=/opt/venv \
    PATH="/opt/venv/bin:$PATH"
WORKDIR /app
COPY pyproject.toml uv.lock ./

FROM base AS checks
RUN uv sync --locked
COPY catraca ./catraca
COPY tests ./tests
ENV RUFF_NO_CACHE=true
USER 10001:10001
CMD ["sh", "-ec", "ruff check . && ruff format --check . && python -m pytest -q -p no:cacheprovider"]

FROM base AS runtime
RUN uv sync --locked --no-dev
COPY catraca ./catraca
USER 10001:10001
EXPOSE 8000
CMD ["uvicorn", "catraca.app:app", "--host", "0.0.0.0", "--port", "8000"]
