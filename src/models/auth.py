from pydantic import BaseModel, field_validator

class LoginIn(BaseModel):
    email: str
    senha: str


    @field_validator("email")
    def validar_email(cls, email: str):
        if len(email.strip()) == 0:
            raise ValueError("O email é obrigatório.")
        return email.strip()

    @field_validator("senha")
    def validar_senha(cls, senha: str):
        if len(senha) < 4:
            raise ValueError("A senha deve conter ao menos 4 dígitos.")
        return senha