from fastapi import APIRouter, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from src.services.auth import AuthService
from src.models.auth import LoginIn
from src.views.auth import LoginOut
from jwt import InvalidTokenError, ExpiredSignatureError

router = APIRouter()
auth_service = AuthService()
oauth2_scheme = OAuth2PasswordBearer("/login")

@router.post("/user", status_code = 201 , response_model = LoginOut)
async def cadastrar_usuario(dados: LoginIn) -> LoginOut:

    try:    
        resposta = await auth_service.cadastrar_usuario(dados.model_dump())
    except ValueError:
        raise HTTPException(status_code = 400, detail = "Email já cadastrado.")
    except Exception:
        raise HTTPException(status_code = 500, detail = "Falha ao cadastrar usuário.")
    
    return resposta


@router.post("/login", status_code = 200 , response_model = LoginOut)
async def login(dados: OAuth2PasswordRequestForm = Depends()) -> LoginOut:
    
    dados_login = {"email": dados.username, "senha": dados.password}
    
    try:    
        resposta = await auth_service.login_usuario(dados_login)
    except ValueError:
        raise HTTPException(status_code = 400, detail = "Senha incorreta.")
    except Exception:
        raise HTTPException(status_code = 404, detail = "Usuário não encontrado.")
    
    return resposta


async def buscar_usuario_por_token(token = Depends(oauth2_scheme)) -> dict:
    try:
        return await auth_service.buscar_usuario_por_token(token)
    except ExpiredSignatureError:
        raise HTTPException(401, detail = "Token expirado.")
    except InvalidTokenError:
        raise HTTPException(401, detail = "Token inválido.")
    except Exception:
        raise HTTPException(404, detail = "Usuário não encontrado.")

@router.get("/perfil", status_code = 200)
async def perfil(usuario = Depends(buscar_usuario_por_token)) -> dict:
    return usuario