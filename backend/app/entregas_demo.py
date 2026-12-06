"""Famílias e entregas fictícias, em memória (RF03, RF04 e RF05).

Substituídas pelo banco PostgreSQL quando a persistência for implementada.
"""
import unicodedata
from datetime import date

from app.regras import ja_retirou_no_mes

def normalizar(texto: str) -> str:
    """Remove acentos e ignora maiúsculas, para a busca por nome (função pura)."""
    decomposto = unicodedata.normalize("NFD", texto)
    sem_acento = "".join(c for c in decomposto if unicodedata.category(c) != "Mn")
    return sem_acento.casefold().strip()


_FAMILIAS = [
    {"id": 1, "nome": "Ana Lima", "bairro": "Jardim Primavera", "pessoas": 4},
    {"id": 2, "nome": "Carlos Souza", "bairro": "Jardim Primavera", "pessoas": 3},
    {"id": 3, "nome": "Beatriz Alves", "bairro": "Vila Nova", "pessoas": 5},
    {"id": 4, "nome": "José Ramos", "bairro": "Vila Nova", "pessoas": 2},
]
_ultimas: dict[int, date] = {}


def reiniciar(hoje: date | None = None) -> None:
    """Estado inicial da demonstração: Ana Lima já retirou a cesta neste mês."""
    hoje = hoje or date.today()
    _ultimas.clear()
    _ultimas[1] = hoje.replace(day=1)


reiniciar()


def buscar_familias(termo: str, hoje: date | None = None) -> list[dict]:
    hoje = hoje or date.today()
    termo = normalizar(termo)
    achadas = []
    for f in _FAMILIAS:
        if termo and termo in normalizar(f["nome"]):
            ultima = _ultimas.get(f["id"])
            achadas.append(
                {
                    **f,
                    "ja_retirou": ja_retirou_no_mes(ultima, hoje),
                    "data": ultima.isoformat() if ultima else None,
                }
            )
    return achadas


def registrar_entrega(familia_id: int, hoje: date | None = None) -> dict:
    """Registra a cesta; recusa se a família já retirou no mês (RF04 e RF05)."""
    hoje = hoje or date.today()
    familia = next((f for f in _FAMILIAS if f["id"] == familia_id), None)
    if familia is None:
        raise LookupError("Família não encontrada.")
    if ja_retirou_no_mes(_ultimas.get(familia_id), hoje):
        raise ValueError("Esta família já retirou a cesta neste mês.")
    _ultimas[familia_id] = hoje
    return {"familia": familia["nome"], "data": hoje.isoformat()}
