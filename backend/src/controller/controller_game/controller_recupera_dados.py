import logging
from sqlalchemy.orm import Session

from services.requests_service.request_game.recupera_dados import recupera_dados
from services.requests_service.request_game.partidas import usuario_possui_partidas

from helper.error_hendler import raise_error  # 👈 padrão centralizado

logger = logging.getLogger(__name__)


def controller_recupera_dados(db: Session, id: str):
    try:
        # 1. Recupera dados básicos do usuário
        nome_usuario = recupera_dados(db, id)

        if not nome_usuario:
            raise_error(
                404,
                "Usuário não encontrado",
                "O usuário informado não existe na base de dados"
            )

        # 2. Verifica se possui partidas
        possui_partidas = usuario_possui_partidas(db, id)


        return {
        "nome": str(nome_usuario['nome']), # Forçamos ser string pura
        "primeira_vez": possui_partidas
    }

    except Exception as e:
        logger.error(f"Erro ao recuperar dados do usuário {id}: {str(e)}", exc_info=True)

        raise_error(
            500,
            "Erro interno",
            "Não foi possível carregar os dados do usuário"
        )