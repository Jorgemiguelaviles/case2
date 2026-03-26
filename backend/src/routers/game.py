from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from helper.helper_db import get_db

# Controllers
from controller.controller_game.controller_recupera_dados import controller_recupera_dados
from controller.controller_game.controller_novo_jogo import controller_novo_jogo
from controller.controller_game.controller_avalia_tentativa import controller_avalia_tentativa
from controller.controller_game.controller_resultado import controller_resultado

# Schemas de Resposta (Saída)
from interfaces.game.usuario_schema import UsuarioDadosResponse
from interfaces.game.novo_jogo_schema import NovoJogoResponse
from interfaces.game.jogada_schema import FeedbackData
from interfaces.game.resultado_schema import ResultadoFinalResponse
from interfaces.game.error_schema import ErrorResponse

game_routers = APIRouter()

# ==============================
# 📥 SCHEMAS DE ENTRADA (JSON)
# ==============================

class NovoJogoRequestSchema(BaseModel):
    id_usuario: str = Field(..., example="68dfb8e5-5875-4b71-b668-b46308fe7f9f")
    dificuldade: str = Field(..., example="facil")


class JogadaRequestSchema(BaseModel):
    id_partida: str = Field(..., example="uuid-da-partida")
    tentativa: str = Field(..., example="#FF0000,#00FF00,#0000FF,#FFFF00")


class ResultadoRequestSchema(BaseModel):
    id_partida: str = Field(..., example="uuid-da-partida")
    dificuldade: str = Field(..., example="medio")
    tempo_partida: int = Field(..., example=120)
    venceu: str = Field(..., example="true")
    historico_tentativas: str = Field(
        ..., example='[["#FF0000","#00FF00"],["#0000FF","#FFFF00"]]'
    )
    historico_feedback: str = Field(
        ..., example='[{"pretos":1,"brancos":2},{"pretos":0,"brancos":3}]'
    )


# ==============================
# 👤 DADOS USUÁRIO
# ==============================
@game_routers.get(
    "/dados_basicos_usuario",
    response_model=UsuarioDadosResponse,
    summary="👤 Recuperar Perfil",
    responses={
        404: {"model": ErrorResponse, "description": "Usuário inexistente"},
        500: {"model": ErrorResponse, "description": "Erro de conexão/banco"}
    }
)
def dados_usuario(id: str, db: Session = Depends(get_db)):
    return controller_recupera_dados(db, id)


# ==============================
# 🚀 NOVO JOGO
# ==============================
@game_routers.post(
    "/novo_jogo",
    response_model=NovoJogoResponse,
    summary="🚀 Iniciar Partida",
    responses={
        400: {"model": ErrorResponse, "description": "Dificuldade inválida"},
        500: {"model": ErrorResponse, "description": "Falha ao gerar partida"}
    }
)
def novo_jogo(data: NovoJogoRequestSchema, db: Session = Depends(get_db)):
    resultado = controller_novo_jogo(db, data.id_usuario, data.dificuldade)
    
    # Entrega os dados soltos (id_partida, lista_cores, n_de_espacos)
    # Certifique-se que o NovoJogoResponse no seu arquivo de interfaces não tem a chave 'response'
    return NovoJogoResponse(**resultado)


# ==============================
# 🧪 VALIDAR TENTATIVA
# ==============================
@game_routers.post(
    "/validar_tentativa",
    response_model=FeedbackData,
    summary="🧪 Validar Jogada",
    responses={
        400: {"model": ErrorResponse, "description": "Cores inválidas"},
        404: {"model": ErrorResponse, "description": "Partida não encontrada"},
        500: {"model": ErrorResponse, "description": "Erro ao processar jogada"}
    }
)
def jogada(data: JogadaRequestSchema, db: Session = Depends(get_db)):
    resultado = controller_avalia_tentativa(db, data.tentativa, data.id_partida)
    

    return resultado


# ==============================
# 🏆 RESULTADO FINAL
# ==============================
@game_routers.post(
    "/resultado_partida",
    response_model=ResultadoFinalResponse,
    summary="🏆 Finalizar Partida",
    responses={
        400: {"model": ErrorResponse, "description": "Dados inválidos"},
        500: {"model": ErrorResponse, "description": "Erro ao salvar resultado"}
    }
)
def resultado_partida(data: ResultadoRequestSchema, db: Session = Depends(get_db)):
    return controller_resultado(
        data.id_partida,
        data.dificuldade,
        data.tempo_partida,
        data.venceu,
        data.historico_tentativas,
        data.historico_feedback,
        db
    )