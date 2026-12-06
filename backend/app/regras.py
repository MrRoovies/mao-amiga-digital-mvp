"""Regras de negócio do estoque (RF02): alerta de vencimento próximo."""
from datetime import date

LIMITE_ALERTA_DIAS = 7


def dias_para_vencer(validade: date, hoje: date | None = None) -> int:
    """Dias entre hoje e a validade (negativo se já venceu)."""
    hoje = hoje or date.today()
    return (validade - hoje).days


def lote_vencido(validade: date, hoje: date | None = None) -> bool:
    return dias_para_vencer(validade, hoje) < 0


def lote_em_alerta(validade: date, hoje: date | None = None) -> bool:
    """Verdadeiro se vence hoje ou em até 7 dias; lote vencido não entra."""
    return 0 <= dias_para_vencer(validade, hoje) <= LIMITE_ALERTA_DIAS


def ja_retirou_no_mes(ultima_entrega: date | None, hoje: date | None = None) -> bool:
    """RF04: verdadeiro se a última entrega foi no mesmo mês e ano de hoje."""
    hoje = hoje or date.today()
    return (
        ultima_entrega is not None
        and (ultima_entrega.year, ultima_entrega.month) == (hoje.year, hoje.month)
    )
