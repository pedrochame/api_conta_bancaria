from pydantic import BaseModel
from datetime import datetime

class TransacaoOut(BaseModel):
    id: int
    id_conta: int
    tipo: str
    data: datetime
    valor: float