from src.schemas.contas import contas
from src.views.conta import ContaOut
from src.views.auth import LoginOut


class ContaService:

    async def cadastrar_conta(self, usuario: LoginOut) -> ContaOut:
        conta = {
            "id": len(contas) + 1,
            "user_id": usuario["id"],
            "saldo": 0,
            "extrato": []
        }
        contas.append(conta)
        return conta
    
    async def buscar_conta_por_id(self, id: int, usuario: dict) -> ContaOut:
        for conta in contas:
            if conta["id"] == id:
                if conta["user_id"] != usuario["id"]:
                    raise PermissionError
                return conta
        return None