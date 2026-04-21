from fastapi import APIRouter, Depends, HTTPException
from src.controllers.auth import buscar_usuario_por_token
from src.views.transacao import TransacaoOut
from src.models.transacao import TransacaoIn
from src.services.transacao import TransacaoService

router = APIRouter()
transacao_service = TransacaoService()

@router.post("/transacao", status_code = 201, response_model = TransacaoOut)
async def cadastrar_transacao(dados: TransacaoIn, usuario = Depends(buscar_usuario_por_token)):
    try:
        transacao = await transacao_service.cadastrar_transacao(dados, usuario)
    except PermissionError:
        raise HTTPException(403, detail = "Conta não pertencente ao usuário.")
    except ValueError:
        raise HTTPException(400, detail = "O valor deve ser menor ou igual ao saldo da conta.")

    if transacao is None:
        raise HTTPException(404, detail = "Conta não encontrada.")
    
    return transacao