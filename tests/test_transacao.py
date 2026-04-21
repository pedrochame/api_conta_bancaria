from tests.conftest import client, cadastro_usuario
from src.schemas.contas import contas
from src.schemas.users import users

def test_cadastrar_transacao_success():

    # Cadastro do usuário
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro_usuario = cadastro_usuario(dados)
    assert "access_token" in resposta_cadastro_usuario

    # Cadastro da conta usando token recebido
    token = resposta_cadastro_usuario["access_token"]
    resposta_cadastro_conta = client.post("/conta", headers = {"Authorization": f"bearer {token}"})
    assert resposta_cadastro_conta.status_code == 201
    conta_id = resposta_cadastro_conta.json()["id"]

    # Cadastro da transação na conta criada
    dados = {"id_conta": conta_id, "valor": 10, "tipo": "deposito"}
    resposta_transacao = client.post("/transacao", headers = {"Authorization" : f"bearer {token}"}, json = dados)
    assert resposta_transacao.status_code == 201

    contas.clear()
    users.clear()

def test_cadastrar_transacao_fail_invalid_type():

    # Cadastro do usuário
    dados = {"email": "teste@teste.com", "senha": "12345"}
    resposta_cadastro_usuario = cadastro_usuario(dados)
    assert "access_token" in resposta_cadastro_usuario

    # Cadastro da conta usando token recebido
    token = resposta_cadastro_usuario["access_token"]
    resposta_cadastro_conta = client.post("/conta", headers = {"Authorization": f"bearer {token}"})
    assert resposta_cadastro_conta.status_code == 201
    conta_id = resposta_cadastro_conta.json()["id"]

    # Cadastro da transação na conta criada
    dados = {"id_conta": conta_id, "valor": 10, "tipo": "adicionar"}
    resposta_transacao = client.post("/transacao", headers = {"Authorization": f"bearer {token}"}, json = dados)
    assert resposta_transacao.status_code == 422

    contas.clear()
    users.clear()