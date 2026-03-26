import logging
import uuid
from sqlalchemy.orm import Session
from pydantic import ValidationError

from services.game_service.gerador_gabarito import gerador_gabarito
from services.game_service.avalia_dificuldade import avalia_dificuldade_quantidades
from services.game_service.gerar_cores import gerar_cores_distintas
from services.requests_service.request_game.gabarito import save_gabarito
from services.requests_service.request_game.partida import criar_partida
from services.validators.jogo.validator_dificuldade import DificuldadeValidator

from helper.error_hendler import raise_error  # 👈 padrão centralizado

logger = logging.getLogger(__name__)

from fastapi import HTTPException # 👈 Adicione este import

def controller_novo_jogo(db: Session, id_usuario: str, dificuldade: str):
    try:
        # 1. Validação da dificuldade
        try:
            dto = DificuldadeValidator(dificuldade=dificuldade)
            nivel = dto.dificuldade
        except ValidationError as e:
            msg = e.errors()[0]['msg'].replace("Value error, ", "")
            raise_error(400, "Configuração inválida", msg)

        # 2. Setup do jogo
        config = avalia_dificuldade_quantidades(nivel)
        cores = gerar_cores_distintas(config['n_de_cores'])

        # 3. Criar partida
        try:
            partida = criar_partida(db, id_usuario, dificuldade)
        except Exception as e:
            logger.error(f"Erro ao criar partida: {e}")
            raise_error(500, "Erro ao iniciar partida", "Não foi possível criar uma nova partida")

        # 4. Gerar e salvar gabarito
        gabarito = gerador_gabarito(config['n_de_cores'], config['n_de_espacos'], cores)
        try:
            save_gabarito(db, gabarito, partida.id_partida)
        except Exception as e:
            logger.error(f"Erro ao salvar gabarito: {e}")
            raise_error(500, "Erro ao preparar jogo", "Falha ao gerar o segredo da partida")

        # 5. Formatação do ID
        id_partida_str = str(uuid.UUID(bytes=partida.id_partida))

        # --- RETORNO LIMPO ---
        # Removi o {"status": "success", "response": ...}
        return {
            "n_de_espacos": config['n_de_espacos'],
            "lista_cores": cores,
            "id_partida": id_partida_str
        }

    except HTTPException as http_e:
        # Repassa os erros 400 e 500 do raise_error sem deixar cair no except genérico
        raise http_e
    except Exception as e:
        logger.error(f"Erro crítico: {str(e)}", exc_info=True)
        raise_error(500, "Erro interno", "Não foi possível iniciar o jogo")