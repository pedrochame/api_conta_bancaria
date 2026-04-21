import dotenv
from src.schemas.users import users
from datetime import datetime, UTC, timedelta
from jwt import PyJWT, InvalidTokenError, ExpiredSignatureError
from src.models.auth import LoginIn
from src.views.auth import LoginOut
from argon2 import PasswordHasher

# Criptografia de senha: Objeto PasswordHasher
pwd = PasswordHasher()

# JWT: Chave secreta e algoritmo para codificar token
CHAVE_SECRETA = dotenv.get_key(".env", "CHAVE_SECRETA")
ALGORITMO = "HS256"
jwt = PyJWT()

class AuthService:

    async def __buscar_usuario_por_id(self, id: int) -> dict:
        for user in users:
            if user["id"] == id:
                return {"id":user["id"], "email":user["email"]}
        
        return None

    async def __buscar_usuario_por_email(self, email: str) -> dict:
        for user in users:
            if user["email"] == email:
                return user
        
        return None

    def codificar_token(self, id: int) -> str:
        return jwt.encode(
            payload   = {"sub": str(id), "exp": datetime.now(UTC) + timedelta(minutes = 60) },
            key       = CHAVE_SECRETA, algorithm = ALGORITMO
        )
    
    def decodificar_token(self, token: str) -> int:    
        try:
            payload = jwt.decode(jwt = token, key = CHAVE_SECRETA, algorithms = ALGORITMO)
            return int(payload["sub"])
        except ExpiredSignatureError:
            raise ExpiredSignatureError("Token expirado.")
        except InvalidTokenError:
            raise InvalidTokenError("Token inválido.")
    
    async def cadastrar_usuario(self, dados: LoginIn) -> LoginOut:

        # 1 - Caso encontre um usuário com o email informado, gerar erro
        if await self.__buscar_usuario_por_email(dados["email"]) is not None:
            raise ValueError
        
        # 2 - Inserir usuário no banco
        user_id = len(users) + 1
        users.append({
            "id": user_id,
            "email": dados["email"],
            "senha": pwd.hash(dados["senha"])
        })
        
        return {"access_token": self.codificar_token(user_id) , "token_type": "bearer"}
    
    async def login_usuario(self, dados: LoginIn) -> LoginOut:

        # 1 - Buscar usuário pelo email
        user = await self.__buscar_usuario_por_email(dados["email"])
        
        # Caso não encontre ou a senha seja diferente da informada, gerar erro
        if user is None:
            raise Exception
        if not pwd.verify(user["senha"] , dados["senha"]):
            raise ValueError
        
        return {"access_token": self.codificar_token(user["id"]) , "token_type": "bearer"}
    
    async def buscar_usuario_por_token(self, token: str) -> dict | None:
        user_id = self.decodificar_token(token)
        print("token decodificado: ",user_id)
        user = await self.__buscar_usuario_por_id(user_id)
        if user is None:
            raise Exception
        
        return user