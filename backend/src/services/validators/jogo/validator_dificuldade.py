from pydantic import BaseModel, field_validator
from typing import Literal


class DificuldadeValidator(BaseModel):
    dificuldade: Literal["facil", "medio", "dificil", "insano"]

    @field_validator("dificuldade", mode="before")
    @classmethod
    def normalizar_dificuldade(cls, v: str):
        if isinstance(v, str):
            return v.strip().lower()
        return v