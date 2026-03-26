import logging
import uuid
from sqlalchemy.orm import Session
from pydantic import ValidationError

from services.game_service.gerar_pontuacao import gerar_pontuacao
from services.requests_service.request_game.save_game import salvar_resultado_completo_db
from services.validators.jogo.validar_save_game import ResultadoPartidaValidator
from helper.error_hendler import raise_error
from services.requests_service.request_game.gabarito import get_gabarito_by_partida

logger = logging.getLogger(__name__)

def controller_resultado(
    id_partida: str,
    dificuldade: str,
    tempo_partida: int,
    venceu: str,
    historico_tentativas: str,
    historico_feedback: str,
    db: Session
):
    try:
        # 1️⃣ Validação
        try:
            dados_validados = ResultadoPartidaValidator(
                id_partida=id_partida,
                dificuldade=dificuldade,
                tempo_partida=tempo_partida,
                venceu=venceu,
                historico_tentativas=historico_tentativas,
                historico_feedback=historico_feedback
            )
        except ValidationError as e:
            msg = e.errors()[0]['msg'].replace("Value error, ", "")
            raise_error(400, "Dados inválidos", msg)

        # 2️⃣ Cálculo de pontuação
        try:
            pontos = gerar_pontuacao(
                qtd_tentativas=len(dados_validados.historico_tentativas),
                foi_vitoria=dados_validados.venceu,
                tempo_partida=dados_validados.tempo_partida,
                dificuldade=dados_validados.dificuldade
            )
        except Exception as e:
            logger.error(f"Erro no cálculo de pontuação: {e}", exc_info=True)
            pontos = 0

        # 3️⃣ Persistência no banco
        try:
            resultado = salvar_resultado_completo_db(db, dados_validados, pontos)
            partida = resultado["partida"]

            # Pegando gabarito
            gabarito_obj = get_gabarito_by_partida(db, partida.id_partida)

            # 🔹 Ajuste crítico: verificar se é objeto ou string
            gabarito = []
            if gabarito_obj:
                first_item = gabarito_obj[0]
                if hasattr(first_item, "cor"):
                    gabarito = [item.cor for item in gabarito_obj]
                else:
                    # assume que já são strings
                    gabarito = list(gabarito_obj)

        except Exception as e:
            logger.error(f"Erro ao persistir resultado: {e}", exc_info=True)
            raise_error(
                500,
                "Erro ao salvar partida",
                "Não foi possível registrar o resultado"
            )

        # 4️⃣ Formatação da resposta
        try:
            id_uuid = str(uuid.UUID(bytes=partida.id_partida))

            return {
                "status": "success",
                "resumo_partida": {
                    "id": id_uuid,
                    "pontuacao": partida.pontuacao_final,
                    "tempo": str(partida.tempo_partida),
                    "rodadas_totais": partida.max_rodada,
                    "gabarito": gabarito
                }
            }

        except Exception as e:
            logger.error(f"Erro ao formatar resposta: {e}", exc_info=True)
            raise_error(
                500,
                "Erro na resposta",
                "Partida salva, mas falha ao gerar resumo"
            )

    except Exception as e:
        logger.error(f"Erro crítico no controller_resultado: {str(e)}", exc_info=True)
        raise_error(
            500,
            "Erro interno",
            "Não foi possível finalizar a partida"
        )