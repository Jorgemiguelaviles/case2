from pydantic import BaseModel, Field

class UsuarioDadosResponse(BaseModel):
    nome: str = Field(..., example="Jorge_Tech")
    primeira_vez: bool = Field(..., example=False)