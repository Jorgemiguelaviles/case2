from pydantic import BaseModel

# 1. Criamos os dados internos
class CadastroData(BaseModel):
    id_usuario: str
    message: str
    nome: str
    email: str
    token: str | None = None

# 2. O Schema principal que o Router usa
class CadastroResponse(BaseModel):
    response: CadastroData # 👈 Aqui está a chave que faltava!

    class Config:
        json_schema_extra = {
            "example": {
                "response": {
                    "id_usuario": "uuid-aqui",
                    "message": "Usuário criado com sucesso",
                    "nome": "jorge",
                    "email": "jorge@gmail.com"
                }
            }
        }