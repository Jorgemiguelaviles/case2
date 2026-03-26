from pydantic import BaseModel, field_validator
import re


class Login_validator(BaseModel):
    username: str
    senha: str

    # 🔹 Username ou Email
    @field_validator("username")
    @classmethod
    def validar_username_ou_email(cls, v: str):
        v = v.strip()

        if not v:
            raise ValueError("Usuário é obrigatório.")

        # Regex de e-mail
        email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
        is_email = re.match(email_regex, v)

        if is_email:
            return v.lower()  # normaliza email

        if len(v) < 3:
            raise ValueError("O usuário deve ser um e-mail válido ou ter pelo menos 3 caracteres")

        if len(v) > 20:
            raise ValueError("O usuário deve ter no máximo 20 caracteres")

        return v

    # 🔹 Senha
    @field_validator("senha")
    @classmethod
    def validar_senha(cls, v: str):
        if not v:
            raise ValueError("Senha é obrigatória.")

        if len(v) < 8:
            raise ValueError("A senha deve ter no mínimo 8 caracteres")

        if not re.search(r"[A-Z]", v):
            raise ValueError("A senha deve conter pelo menos uma letra maiúscula")

        if not re.search(r"[a-z]", v):
            raise ValueError("A senha deve conter pelo menos uma letra minúscula")

        if not re.search(r"[0-9]", v):
            raise ValueError("A senha deve conter pelo menos um número")

        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", v):
            raise ValueError("A senha deve conter pelo menos um caractere especial (ex: @, #, $, %)")

        return v