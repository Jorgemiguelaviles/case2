from pydantic import BaseModel, Field

class ErrorResponse(BaseModel):
    detail: str = Field(..., example="Mensagem de erro explicativa")