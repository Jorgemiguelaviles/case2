import datetime
from requests import Session
from fastapi import HTTPException
from pydantic import ValidationError
import logging
from sqlalchemy.orm import Session

from services.dashboard_service.verificar_label_tempo import verificar_label_tempo
from services.requests_service.request_dash.gerar_dados_tempo import gerar_dados_tempo
from services.requests_service.request_dash.gerar_dados_barra import gerar_dados_barra
from services.requests_service.request_dash.gerar_dados_pizza import gerar_dados_pizza  # 👈 importar certo
from services.validators.dashboard.data_validator import DashboardRequestValidator
from helper.error_hendler import raise_error

logger = logging.getLogger(__name__)

def controller_dashboard(
    tipo_filtro: str,
    db: Session,
    id_user_request: str,
    data_inicio: str = None,
    data_fim: str = None,
    categoria: str = None
):
    try:
        # Ajusta datas com defaults inteligentes
        if not data_fim:
            data_fim = datetime.datetime.now().strftime("%Y-%m-%d")
        if not data_inicio:
            data_inicio = "1970-01-01"  # Easter egg nerd 😏

        # 1. Validação do DTO
        try:
            dto = DashboardRequestValidator(
                tipo_filtro=tipo_filtro,
                id_user_request=id_user_request,
                data_inicio=data_inicio,
                data_fim=data_fim,
                categoria=categoria
            )
        except ValidationError as e:
            logger.warning(f"⚠️ Erro de validação nos filtros: {e.json()}")
            raise_error(400, "Filtros inválidos", "Verifique os parâmetros enviados")

        # 2. Processamento das labels de tempo
        labels_tempo = verificar_label_tempo(dto.data_inicio, dto.data_fim)

        # 3. Services
        grafico_de_tempo = gerar_dados_tempo(dto, db, labels_tempo)
        barras = gerar_dados_barra(dto, db)
        pizza = gerar_dados_pizza(dto, db)

        return {
            "status": "success",
            "response": {
                "tempo_partida": grafico_de_tempo,
                "pizza": pizza,  # agora sim vai funcionar
                "barras": barras
            }
        }

    except Exception as e:
        logger.error(f"🔥 ERRO CRÍTICO NO DASHBOARD: {str(e)}", exc_info=True)
        raise_error(
            500,
            "Erro interno",
            "Não foi possível gerar os dados do dashboard"
        )