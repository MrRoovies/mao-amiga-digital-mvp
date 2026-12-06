from datetime import date

from fastapi.testclient import TestClient

from app.estoque_demo import lotes_em_alerta, lotes_vencidos
from app.main import app

cliente = TestClient(app)
HOJE = date(2026, 11, 14)


def test_lista_ordenada_e_sem_vencidos():
    lista = lotes_em_alerta(HOJE)
    assert [l["item"] for l in lista] == ["Arroz", "Óleo", "Feijão"]
    assert [l["dias"] for l in lista] == [2, 4, 6]


def test_lote_vencido_e_contado_como_bloqueado():
    assert lotes_vencidos(HOJE) == 1


def test_endpoint_de_alertas():
    r = cliente.get("/api/alertas")
    assert r.status_code == 200
    assert len(r.json()["alertas"]) == 3


def test_interface_e_servida_na_raiz():
    r = cliente.get("/")
    assert r.status_code == 200
    assert "Mão Amiga Digital" in r.text
