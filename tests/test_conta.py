from tests.conftest import client, cadastro_usuario
from src.schemas.contas import contas
from src.schemas.users import users

def test_cadastro_conta_success():

    # Cadastro do usuário
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro_usuario = cadastro_usuario(dados)
    assert "access_token" in resposta_cadastro_usuario

    # Cadastro da conta usando token recebido
    token = resposta_cadastro_usuario["access_token"]
    resposta_cadastro_conta = client.post("/conta", headers = {"Authorization": f"bearer {token}"})
    assert resposta_cadastro_conta.status_code == 201

    contas.clear()
    users.clear()

def test_cadastro_conta_fail():
    resposta = client.post("/conta")
    assert resposta.status_code == 401

def test_buscar_conta_success():

    # Cadastro do usuário
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro_usuario = cadastro_usuario(dados)
    assert "access_token" in resposta_cadastro_usuario

    # Cadastro da conta usando token recebido
    token = resposta_cadastro_usuario["access_token"]
    resposta_cadastro_conta = client.post("/conta", headers = {"Authorization": f"bearer {token}"})
    assert resposta_cadastro_conta.status_code == 201
    conta_id = resposta_cadastro_conta.json()["id"]

    # Busca pela conta que foi criada
    resposta_buscar_conta = client.get(f"/conta/{conta_id}", headers = {"Authorization": f"bearer {token}"})
    assert resposta_buscar_conta.status_code == 200

    contas.clear()
    users.clear()


def test_buscar_conta_fail():

    # Cadastro do usuário
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro_usuario = cadastro_usuario(dados)
    assert "access_token" in resposta_cadastro_usuario

    # Cadastro da conta usando token recebido
    token = resposta_cadastro_usuario["access_token"]
    resposta_cadastro_conta = client.post("/conta", headers = {"Authorization": f"bearer {token}"})
    assert resposta_cadastro_conta.status_code == 201
    conta_id = resposta_cadastro_conta.json()["id"]

    # Busca pela conta com id diferente do que foi criado
    resposta_buscar_conta = client.get(f"/conta/{conta_id+1}", headers = {"Authorization": f"bearer {token}"})
    assert resposta_buscar_conta.status_code == 404

    contas.clear()
    users.clear()