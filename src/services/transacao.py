from src.models.transacao import TransacaoIn
from src.views.transacao import TransacaoOut
from src.schemas.contas import contas
from datetime import datetime, UTC

class TransacaoService:

    async def cadastrar_transacao(self, transacao: TransacaoIn, usuario: dict) -> TransacaoOut:
        
        nova_transacao = transacao.model_dump()
        
        for conta in contas:
            if conta["id"] == nova_transacao["id_conta"]:
                
                if conta["user_id"] != usuario["id"]:
                    raise PermissionError

                nova_transacao["user_id"] = usuario["id"]
                nova_transacao["id"] = len(conta["extrato"]) + 1
                nova_transacao["data"] = datetime.now(UTC)
                

                if nova_transacao["tipo"] == "saque":
                    
                    if nova_transacao["valor"] > conta["saldo"]:
                        raise ValueError
                    
                    valor = -1 * nova_transacao["valor"]
                        
                else:
                    valor = nova_transacao["valor"]

                conta["saldo"] += valor
                conta["extrato"].append(nova_transacao)
                
                return nova_transacao

        return None