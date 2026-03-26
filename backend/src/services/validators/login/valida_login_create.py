from pydantic import BaseModel, field_validator, model_validator
import re


class Login_create_validator(BaseModel):
    username: str
    email: str
    senha: str

    # 🔹 Validação de email (com mensagem customizada)
    @model_validator(mode='before')
    @classmethod
    def validar_email(cls, data):
        email = data.get('email')

        if not email:
            raise ValueError("E-mail é obrigatório.")

        email = email.strip().lower()

        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'

        if not re.match(email_regex, email):
            raise ValueError("O e-mail informado é inválido. Use o formato: nome@exemplo.com")

        data['email'] = email
        return data

    # 🔹 Username
    @field_validator("username")
    @classmethod
    def validar_username(cls, v: str):
        v = v.strip()

        if len(v) < 3:
            raise ValueError("O nome de usuário deve ter pelo menos 3 caracteres")

        if len(v) > 20:
            raise ValueError("O nome de usuário deve ter no máximo 20 caracteres")

        return v

    # 🔹 Senha forte
    @field_validator("senha")
    @classmethod
    def validar_senha(cls, v: str):
        if len(v) < 8:
            raise ValueError("A senha deve ter no mínimo 8 caracteres")

        if not re.search(r"[A-Z]", v):
            raise ValueError("A senha deve conter ao menos uma letra maiúscula")

        if not re.search(r"[a-z]", v):
            raise ValueError("A senha deve conter ao menos uma letra minúscula")

        if not re.search(r"[0-9]", v):
            raise ValueError("A senha deve conter ao menos um número")

        return v