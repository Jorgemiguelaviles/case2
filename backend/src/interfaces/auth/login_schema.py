from pydantic import BaseModel

# 1. Representa os dados do usuário
class UserData(BaseModel):
    id_usuario: str  # Mudamos de 'id' para 'id_usuario' para bater com o log
    nome: str        # Mudamos de 'username' para 'nome' para bater com o log
    email: str

# 2. O que vem dentro da chave 'response'
class LoginData(BaseModel):
    message: str
    token: str
    user: UserData


class LoginRequest(BaseModel):
    username: str
    senha: str

    class Config:
        json_schema_extra = {
            "example": {
                "username": "jorge",
                "senha": "123456"
            }
        }


class UserResponse(BaseModel):
    id: int
    username: str


class LoginResponse(BaseModel):
    response: LoginData

    class Config:
        json_schema_extra = {
            "example": {
                "token": "jwt_token_aqui",
                "user": {
                    "id": 1,
                    "username": "jorge"
                }
            }
        }