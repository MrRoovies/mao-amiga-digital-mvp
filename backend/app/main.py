from fastapi import FastAPI

app = FastAPI(title="Mão Amiga Digital API")


@app.get("/saude")
def saude() -> dict:
    """Rota simples para conferir se a API está no ar."""
    return {"status": "ok"}
