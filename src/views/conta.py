from pydantic import BaseModel
from src.views.transacao import TransacaoOut

class ContaOut(BaseModel):
    id: int
    user_id: int
    saldo: float
    extrato: list[TransacaoOut]