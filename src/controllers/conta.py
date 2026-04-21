from fastapi import APIRouter, Depends, HTTPException
from src.views.conta import ContaOut
from src.views.transacao import TransacaoOut
from src.controllers.auth import buscar_usuario_por_token
from src.services.conta import ContaService

router = APIRouter()
conta_service = ContaService()

@router.post("/conta", status_code = 201, response_model = ContaOut)
async def cadastrar_conta(usuario = Depends(buscar_usuario_por_token)) -> ContaOut:
    return await conta_service.cadastrar_conta(usuario)

@router.get("/conta/{id_conta}", status_code = 200, response_model = ContaOut)
async def buscar_conta(id_conta: int, usuario = Depends(buscar_usuario_por_token)) -> ContaOut:
    try:
        conta = await conta_service.buscar_conta_por_id(id_conta, usuario)
    except PermissionError:
        raise HTTPException(403, detail = "Conta não pertencente ao usuário.")
    
    if conta is None:
        raise HTTPException(404, detail = "Conta não encontrada.")
    
    return conta

@router.get("/conta/{id_conta}/extrato", status_code = 200)
async def buscar_extrato(id_conta: int, usuario = Depends(buscar_usuario_por_token)) -> list[TransacaoOut]:
    try:
        conta = await conta_service.buscar_conta_por_id(id_conta, usuario)
    except PermissionError:
        raise HTTPException(403, detail = "Conta não pertencente ao usuário.")
    
    if conta is None:
        raise HTTPException(404, detail = "Conta não encontrada.")
    
    return conta["extrato"]