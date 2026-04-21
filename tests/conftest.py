from fastapi.testclient import TestClient
from src.main import app

client = TestClient(app)

def cadastro_usuario(dados: dict):
    resposta = client.post("/user", json=dados)
    assert resposta.status_code == 201
    return resposta.json()