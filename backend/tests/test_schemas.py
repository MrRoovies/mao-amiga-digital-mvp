from datetime import date
from uuid import uuid4

import pytest
from pydantic import ValidationError

from app.schemas import LoteEntrada


def _dados(**mudancas):
    base = {
        "item_id": uuid4(),
        "quantidade": 5,
        "data_validade": date(2026, 12, 10),
        "data_entrada": date(2026, 11, 14),
    }
    base.update(mudancas)
    return base


def test_lote_valido():
    assert LoteEntrada(**_dados()).quantidade == 5


def test_quantidade_zero_ou_negativa_e_recusada():
    for q in (0, -1):
        with pytest.raises(ValidationError):
            LoteEntrada(**_dados(quantidade=q))


def test_validade_obrigatoria():
    dados = _dados()
    del dados["data_validade"]
    with pytest.raises(ValidationError):
        LoteEntrada(**dados)


def test_validade_anterior_a_entrada_e_recusada():
    with pytest.raises(ValidationError):
        LoteEntrada(**_dados(data_validade=date(2026, 11, 1)))
