from datetime import date

import pytest
from fastapi.testclient import TestClient

from app import entregas_demo
from app.main import app
from app.regras import ja_retirou_no_mes

cliente = TestClient(app)


@pytest.fixture(autouse=True)
def estado_limpo():
    entregas_demo.reiniciar()


def test_regra_ja_retirou_no_mes():
    hoje = date(2026, 11, 14)
    assert ja_retirou_no_mes(date(2026, 11, 3), hoje)
    assert not ja_retirou_no_mes(date(2026, 10, 30), hoje)
    assert not ja_retirou_no_mes(None, hoje)


def test_busca_informa_quem_ja_retirou():
    ana = cliente.get("/api/familias", params={"q": "ana"}).json()[0]
    assert ana["ja_retirou"] is True


def test_busca_sem_resultado_e_vazia():
    assert cliente.get("/api/familias", params={"q": "zzz"}).json() == []


def test_entrega_registrada_e_depois_recusada_por_duplicidade():
    assert cliente.post("/api/entregas", json={"familia_id": 2}).status_code == 201
    segunda = cliente.post("/api/entregas", json={"familia_id": 2})
    assert segunda.status_code == 409


def test_entrega_para_quem_ja_retirou_e_recusada():
    assert cliente.post("/api/entregas", json={"familia_id": 1}).status_code == 409


def test_familia_inexistente():
    assert cliente.post("/api/entregas", json={"familia_id": 99}).status_code == 404


def test_pagina_de_entrega_e_servida():
    assert "Registrar entrega" in cliente.get("/entrega.html").text


@pytest.mark.parametrize("termo", ["jose", "JOSÉ", "José", "  josé "])
def test_busca_ignora_acentos_e_maiusculas(termo):
    nomes = [f["nome"] for f in cliente.get("/api/familias", params={"q": termo}).json()]
    assert nomes == ["José Ramos"]


def test_normalizar_e_funcao_pura():
    assert entregas_demo.normalizar("  ÁÇaí ") == "acai"
