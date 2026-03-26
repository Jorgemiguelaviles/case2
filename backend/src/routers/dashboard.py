from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import Optional
from pydantic import BaseModel, Field

from controller.controller_dashboard.controller_dashboard import controller_dashboard
from controller.controller_dashboard.controller_ranking import controller_ranking
from helper.helper_db import get_db

from interfaces.dashboard.ranking import RankingResponse
from interfaces.dashboard.dashboard import DashboardResponse
from interfaces.game.error_schema import ErrorResponse

dashboard_routers = APIRouter()


# ==============================
# 📥 SCHEMA DE ENTRADA (JSON)
# ==============================
class DashboardRequestSchema(BaseModel):
    tipo_filtro: Optional[str] = Field(
        None, example="meu", description="Tipo de filtro: meu, todos ou ranking"
    )
    categoria: Optional[str] = Field(
        "partidas", example="partidas", description="Categoria do relatório"
    )
    data_inicio: Optional[str] = Field(
        None, example="2024-01-01", description="Data inicial (YYYY-MM-DD)"
    )
    data_fim: Optional[str] = Field(
        None, example="2024-01-31", description="Data final (YYYY-MM-DD)"
    )
    id_user: Optional[str] = Field(
        None, example="uuid-do-usuario", description="ID do usuário"
    )


# ==============================
# 📊 DASHBOARD
# ==============================
@dashboard_routers.post(
    "/relatorios/partidas",
    response_model=DashboardResponse,
    summary="📊 Gerar Dashboard",
    description="Gera dados estatísticos para gráficos (tempo, barras, etc).",
    status_code=status.HTTP_200_OK,
    responses={
        400: {"model": ErrorResponse, "description": "Filtros inválidos"},
        500: {"model": ErrorResponse, "description": "Erro interno ao gerar dashboard"}
    }
)
def relatorios_partidas(
    data: DashboardRequestSchema,
    db: Session = Depends(get_db)
):
    return controller_dashboard(
            data.tipo_filtro,
            db,
            data.id_user,
            data.data_inicio,
            data.data_fim,
            data.categoria
        )


# ==============================
# 🏆 RANKING
# ==============================
@dashboard_routers.get(
    "/recupera_ranking",
    response_model=RankingResponse,
    summary="🏆 Ranking Global",
    description="Retorna o ranking dos melhores jogadores.",
    responses={
        500: {"model": ErrorResponse, "description": "Erro ao carregar ranking"}
    }
)
def recupera_ranking(db: Session = Depends(get_db)):
    return controller_ranking(db)