from fastapi import FastAPI
from src.controllers.auth import router as auth_router
from src.controllers.conta import router as conta_router
from src.controllers.transacao import router as transacao_router

app = FastAPI()
app.include_router(auth_router)
app.include_router(conta_router)
app.include_router(transacao_router)