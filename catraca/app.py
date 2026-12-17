from fastapi import FastAPI

app = FastAPI(title="Catraca")


@app.get("/healthz")
def health() -> dict[str, str]:
    return {"status": "ok"}
