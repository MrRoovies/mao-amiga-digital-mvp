from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles

from app.entregas_demo import buscar_familias, registrar_entrega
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


@app.get("/api/familias")
def familias(q: str = "") -> list[dict]:
    return buscar_familias(q)


class EntregaEntrada(BaseModel):
    familia_id: int


@app.post("/api/entregas", status_code=201)
def entregas(dados: EntregaEntrada) -> dict:
    try:
        return registrar_entrega(dados.familia_id)
    except LookupError:
        raise HTTPException(status_code=404, detail="Família não encontrada.")
    except ValueError as erro:
        raise HTTPException(status_code=409, detail=str(erro))


# A interface é servida por último, para não encobrir as rotas da API.
app.mount(
    "/",
    StaticFiles(directory=Path(__file__).parent / "static", html=True),
    name="interface",
)
