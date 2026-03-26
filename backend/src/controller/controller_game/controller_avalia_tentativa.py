import logging
from sqlalchemy.orm import Session
from pydantic import ValidationError

from services.game_service.formatar_tentativa_lista import formatar_tentativa_lista
from services.validators.jogo.validators_cores import CorValidator
from services.game_service.avalia_tentaiva import avalia_tentativa
from services.requests_service.request_game.gabarito import get_gabarito_by_partida

from helper.error_hendler import raise_error  # 👈 padrão centralizado

logger = logging.getLogger(__name__)


def controller_avalia_tentativa(db: Session, tentativa: str, id_partida: str):
    try:
        # 1. Formatação + validação
        lista_tentativa = formatar_tentativa_lista(tentativa)

        try:
            dto = CorValidator(root=lista_tentativa)
            lista_validada = dto.root
        except ValidationError as e:
            msg = e.errors()[0]['msg'].replace("Value error, ", "")
            raise_error(400, "Tentativa inválida", msg)

        # 2. Buscar gabarito
        gabarito = get_gabarito_by_partida(db, id_partida)
        lista_validada = [cor.lower() for cor in lista_validada]
        gabarito = [cor.lower() for cor in gabarito]

        if not gabarito:
            raise_error(
                404,
                "Partida não encontrada",
                "A partida não existe ou já foi encerrada"
            )

        # 3. Avaliação
        resultado = avalia_tentativa(lista_validada, gabarito)
        

        # AQUI ESTAVA O ERRO: Mapeamento de chaves invertido
        return {
            # Se Branco é EXATO, ele deve ir para o campo que indica acerto total
            "cinza": resultado.get('pinos_cinzas', 0), 
            # Se Cinza é COR CERTA/LUGAR ERRADO, ele mapeia para o secundário
            "brancos": resultado.get('pinos_branco', 0),
            "vitoria": resultado.get('venceu_partida', False)
        }

    except Exception as e:
        logger.error(
            f"Erro ao avaliar tentativa na partida {id_partida}: {str(e)}",
            exc_info=True
        )

        raise_error(
            500,
            "Erro interno",
            "Não foi possível processar sua jogada"
        )