from datetime import date

from app.regras import dias_para_vencer, lote_em_alerta, lote_vencido

HOJE = date(2026, 11, 14)


def test_dias_para_vencer():
    assert dias_para_vencer(date(2026, 11, 16), HOJE) == 2


def test_alerta_dentro_de_7_dias():
    assert lote_em_alerta(date(2026, 11, 21), HOJE)  # exatamente 7 dias


def test_sem_alerta_depois_de_7_dias():
    assert not lote_em_alerta(date(2026, 11, 22), HOJE)  # 8 dias


def test_vence_hoje_entra_no_alerta():
    assert lote_em_alerta(HOJE, HOJE)


def test_lote_vencido_nao_entra_no_alerta():
    assert lote_vencido(date(2026, 11, 13), HOJE)
    assert not lote_em_alerta(date(2026, 11, 13), HOJE)
