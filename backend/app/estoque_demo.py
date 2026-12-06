"""Dados fictícios de estoque, em memória, para demonstrar o alerta (RF02).

Substituídos pelo banco PostgreSQL quando a persistência for implementada.
"""
from datetime import date, timedelta

from app.regras import dias_para_vencer, lote_em_alerta, lote_vencido


def _lotes_demo(hoje: date) -> list[dict]:
    return [
        {"item": "Arroz", "quantidade": "5 kg", "validade": hoje + timedelta(days=2)},
        {"item": "Óleo", "quantidade": "900 ml", "validade": hoje + timedelta(days=4)},
        {"item": "Feijão", "quantidade": "1 kg", "validade": hoje + timedelta(days=6)},
        {"item": "Macarrão", "quantidade": "500 g", "validade": hoje + timedelta(days=30)},
        {"item": "Farinha", "quantidade": "1 kg", "validade": hoje - timedelta(days=3)},
    ]


def lotes_em_alerta(hoje: date | None = None) -> list[dict]:
    """Lotes que vencem em até 7 dias, do que vence primeiro ao último."""
    hoje = hoje or date.today()
    saida = []
    for lote in _lotes_demo(hoje):
        if lote_em_alerta(lote["validade"], hoje):
            saida.append(
                {
                    "item": lote["item"],
                    "quantidade": lote["quantidade"],
                    "dias": dias_para_vencer(lote["validade"], hoje),
                }
            )
    return sorted(saida, key=lambda x: x["dias"])


def lotes_vencidos(hoje: date | None = None) -> int:
    hoje = hoje or date.today()
    return sum(lote_vencido(l["validade"], hoje) for l in _lotes_demo(hoje))
