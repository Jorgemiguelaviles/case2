from pydantic import BaseModel
from typing import Any, List, Dict

# ===== Modelos de gráfico =====
class TempoPartida(BaseModel):
    labels: List[str]
    datasets: List[Dict[str, Any]]  # "label", "data", "borderColor", "backgroundColor", "fill"
    media_periodo: float
    unidade: str
    periodo: Dict[str, str]  # {"de": "...", "ate": "..."}

class PizzaChart(BaseModel):
    labels: List[str]
    data: List[int]
    max_valor: int

class BarraChart(BaseModel):
    labels: List[str]
    data: List[int]
    max_valor: int

# ===== Dados do dashboard =====
class DashboardData(BaseModel):
    tempo_partida: TempoPartida
    pizza: PizzaChart
    barras: BarraChart

# ===== Response final =====
class DashboardResponse(BaseModel):
    status: str
    response: DashboardData  # ⚠️ mantém "response" igual ao controller

    class Config:
        schema_extra = {
            "example": {
                "status": "success",
                "response": {
                    "tempo_partida": {
                        "labels": ["19/03", "20/03", "21/03", "22/03", "23/03", "24/03", "25/03"],
                        "datasets": [
                            {
                                "label": "Partidas Jogadas",
                                "data": [0, 0, 0, 0, 0, 0, 6],
                                "borderColor": "#00f2ff",
                                "backgroundColor": "rgba(0, 242, 255, 0.1)",
                                "fill": True
                            }
                        ],
                        "media_periodo": 0.86,
                        "unidade": "partidas",
                        "periodo": {"de": "1970-01-01", "ate": "2026-03-25"}
                    },
                    "pizza": {
                        "labels": [],
                        "valores": []
                    },
                    "barras": {
                        "labels": ["Fácil", "Médio", "Difícil", "Insano"],
                        "data": [6, 0, 0, 0],
                        "max_valor": 7
                    }
                }
            }
        }