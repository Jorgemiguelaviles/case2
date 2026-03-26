import logging
from sqlalchemy.orm import Session

from services.dashboard_service.formatar_para_angular import formatar_ranking_para_front
from services.dashboard_service.rankear_melhores_partidas import obter_ranking_global

from helper.error_hendler import raise_error  # padrão novo

logger = logging.getLogger(__name__)

def controller_ranking(db: Session):
    try:
        # 1️⃣ Buscar dados no banco
        ranking_global = obter_ranking_global(db)

        # 2️⃣ Caso vazio → retorna estrutura válida
        if not ranking_global:
            return {
                "ranking": []  # ⚡ chave obrigatória para o Pydantic
            }

        # 3️⃣ Formatação dos dados
        try:
            ranking_formatado = formatar_ranking_para_front(ranking_global)

            # ✅ Retorna dicionário compatível com RankingResponse
            return {
                "ranking": ranking_formatado
            }

        except Exception as e:
            logger.error(f"Erro ao formatar ranking: {str(e)}", exc_info=True)
            raise_error(
                500,
                "Erro interno",
                "Falha ao processar os dados do ranking"
            )

    except Exception as e:
        logger.error(f"Erro crítico no controller_ranking: {str(e)}", exc_info=True)
        raise_error(
            500,
            "Erro interno",
            "Não foi possível carregar o ranking no momento"
        )