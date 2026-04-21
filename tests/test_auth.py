from tests.conftest import client, cadastro_usuario
from src.schemas.users import users

def test_cadastro_success():

    dados = {"email": "teste@teste.com", "senha": "12345teste"}

    resposta = client.post("/user", json=dados)
    resposta_dados = resposta.json()

    assert resposta.status_code == 201
    assert "access_token" in resposta_dados

    users.clear()

def test_cadastro_fail():

    dados = {"email": "teste@teste.com", "senha": "123"}

    resposta = client.post("/user", json=dados)

    assert resposta.status_code == 422


def test_login_success():

    dados = {"email": "teste@teste.com", "senha": "12345"}
    cadastro_usuario(dados)

    resposta = client.post(
        "/login", data={"username": dados["email"], "password": dados["senha"]})
    resposta_dados = resposta.json()

    assert resposta.status_code == 200
    assert "access_token" in resposta_dados

    users.clear()


def test_login_fail():

    dados = {"email": "teste@teste.com", "senha": "12345"}

    resposta = client.post(
        "/login", data={"username": dados["email"], "password": dados["senha"]})

    assert resposta.status_code == 404


def test_perfil_success():
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro = cadastro_usuario(dados)
    token = resposta_cadastro["access_token"]

    resposta = client.get("/perfil", headers={"Authorization": f"bearer {token}"})
    assert resposta.status_code == 200

    users.clear()