FROM python:3.13-slim-bookworm@sha256:f0fa218d5b06f9b9235024fa061cde2cb141f726de52134471053d2d9b5324a3
WORKDIR /agent
COPY worker.py .
USER 10001:10001
ENTRYPOINT ["python","-u","worker.py"]
