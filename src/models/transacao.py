from pydantic import BaseModel, field_validator

class TransacaoIn(BaseModel):
    id_conta: int
    valor: float
    tipo: str

    @field_validator("valor")
    def validar_valor(cls, valor: float):
        if valor <= 0:
            raise ValueError("O valor deve ser positivo.")
        return valor

    @field_validator("tipo")
    def validar_tipo(cls, tipo: str):
        if tipo not in ["saque","deposito"]:
            raise ValueError("O tipo deve ser 'saque' ou 'depósito'.")
        return tipo
    

# Código para validar modelo
# TransacaoIn.model_validate({"id_conta":1,"valor":10,"tipo":"saque"})