# schemas/common/error_schema.py

from pydantic import BaseModel
from typing import Optional

class ErrorResponse(BaseModel):
    status: str
    message: str
    detail: Optional[str] = None
    code: int

    class Config:
        json_schema_extra = {
            "example": {
                "status": "error",
                "message": "Erro nos dados",
                "detail": "Email inválido",
                "code": 400
            }
        }