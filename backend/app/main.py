from pathlib import Path

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from app.estoque_demo import lotes_em_alerta, lotes_vencidos

app = FastAPI(title="Mão Amiga Digital API")


@app.get("/saude")
def saude() -> dict:
    """Rota simples para conferir se a API está no ar."""
    return {"status": "ok"}


@app.get("/api/alertas")
def alertas() -> dict:
    """Lotes que vencem em até 7 dias (RF02); vencidos ficam bloqueados."""
    return {"alertas": lotes_em_alerta(), "bloqueados": lotes_vencidos()}


# A interface é servida por último, para não encobrir as rotas da API.
app.mount(
    "/",
    StaticFiles(directory=Path(__file__).parent / "static", html=True),
    name="interface",
)
