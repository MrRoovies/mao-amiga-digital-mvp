"""Esquemas de entrada da API. Validação no servidor (RF01 e RNF02)."""
from datetime import date
from uuid import UUID

from pydantic import BaseModel, Field, model_validator


class LoteEntrada(BaseModel):
    """Dados para registrar a entrada de um lote de doação."""

    item_id: UUID
    quantidade: float = Field(gt=0, description="Quantidade recebida, maior que zero")
    data_validade: date
    data_entrada: date
    doador: str | None = Field(default=None, max_length=120)

    @model_validator(mode="after")
    def validade_nao_anterior_a_entrada(self) -> "LoteEntrada":
        if self.data_validade < self.data_entrada:
            raise ValueError("A validade não pode ser anterior à data de entrada.")
        return self
