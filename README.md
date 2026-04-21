# API Conta Bancária

Esta é uma API REST desenvolvida com FastAPI para gerenciamento de contas bancárias. O projeto faz parte de um desafio de bootcamp e implementa funcionalidades como cadastro de transações (depósitos e saques), exibição de extrato e autenticação com JWT.

## Funcionalidades

- **Cadastro de Usuários**: Permite criar contas de usuário com email e senha.
- **Autenticação JWT**: Login para obter tokens de acesso, necessários para operações protegidas.
- **Gerenciamento de Contas**: Criar e buscar contas bancárias associadas a usuários.
- **Transações**: Cadastrar depósitos e saques, com validações (valores positivos, saldo suficiente para saques).
- **Extrato**: Exibir histórico de transações de uma conta.
- **Validações**: Não permite operações inválidas, como valores negativos ou saques acima do saldo.
- **Documentação Automática**: Acesse `/docs` para a documentação interativa gerada pelo FastAPI.

## Tecnologias Utilizadas

- **FastAPI**: Framework para construção da API.
- **Python 3.12+**: Linguagem de programação.
- **Pydantic**: Para validações de dados e modelos.
- **JWT (PyJWT)**: Para autenticação e tokens.
- **Passlib**: Para hashing de senhas.
- **Poetry**: Para gerenciamento de dependências.
- **Pytest**: Para testes unitários.
- **Uvicorn**: Servidor ASGI para rodar a aplicação.

## Instalação

1. **Clone o repositório** (se aplicável) ou navegue até a pasta do projeto.

2. **Instale as dependências** usando Poetry:
   ```bash
   poetry install
   ```

3. **Crie um arquivo `.env` na raiz** do projeto e adicione uma chave chamada `CHAVE_SECRETA` com um valor qualquer. Exemplo:
   ```env
   CHAVE_SECRETA=minha_chave_secreta
   ```

4. **Ative o ambiente virtual** (opcional, mas recomendado):
   ```bash
   poetry shell
   ```

## Como Rodar

1. **Execute o servidor**:
   ```bash
   uvicorn src.main:app --reload
   ```
   - A API estará disponível em `http://127.0.0.1:8000`.
   - Documentação: `http://127.0.0.1:8000/docs`.

2. **Para parar o servidor**: Pressione `Ctrl + C` no terminal.

## Endpoints Principais

### Autenticação
- `POST /user`: Cadastra um novo usuário. Corpo: `{"email": "exemplo@email.com", "senha": "senha123"}`.
- `POST /login`: Faz login e retorna token JWT. Use `OAuth2PasswordRequestForm` (username=email, password=senha).

### Contas
- `POST /conta`: Cria uma nova conta para o usuário logado. Requer token JWT no header `Authorization: Bearer <token>`.
- `GET /conta/{id_conta}`: Busca detalhes de uma conta. Requer token.
- `GET /conta/{id_conta}/extrato`: Exibe o extrato (lista de transações). Requer token.

### Transações
- `POST /transacao`: Cadastra uma transação. Corpo: `{"id_conta": 1, "valor": 100.0, "tipo": "deposito"}` ou `"saque"`. Requer token.

**Nota**: Todos os endpoints protegidos exigem o header `Authorization: Bearer <token>`.

## Testes

Para rodar os testes:
```bash
pytest
```

Os testes cobrem cenários de sucesso e falha para autenticação, contas e transações.

## Estrutura do Projeto

```
api_conta_bancaria/
├── src/
│   ├── controllers/  # Endpoints da API
│   ├── models/       # Modelos de entrada (Pydantic)
│   ├── schemas/      # Dados em memória (simulando BD)
│   ├── services/     # Lógica de negócio
│   └── views/        # Modelos de saída
├── tests/            # Testes unitários
├── pyproject.toml    # Configuração do Poetry
└── README.md         # Este arquivo
```

## Contribuição

Este projeto é para fins educacionais. Sinta-se à vontade para sugerir melhorias ou reportar issues.

## Licença

Não especificada.
