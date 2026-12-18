FROM python:3.13-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3 AS base
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /agent
COPY worker.py .
COPY --chmod=755 entrypoint.sh /usr/local/bin/catraca-agent
USER 10001:10001
ENTRYPOINT ["/usr/local/bin/catraca-agent"]

FROM base AS checks
COPY tests ./tests
CMD ["gates"]

FROM base AS runtime
CMD ["prod"]
