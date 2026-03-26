from pydantic import BaseModel, Field
from typing import List

class ResumoPartida(BaseModel):
    id: str = Field(..., example="550e8400-e29b-41d4-a716-446655440000")
    pontuacao: int = Field(..., example=1250)
    tempo: str = Field(..., example="00:02:30")
    rodadas_totais: int = Field(..., example=6)
    gabarito: List[str] = Field(..., example=["#c618f2", "#c6f218", "#186ff2", "#f21818"])  # cores corretas

class ResultadoFinalResponse(BaseModel):
    resumo_partida: ResumoPartida