import logging
from sqlalchemy.orm import Session
from pydantic import ValidationError

from services.validators.login.valida_login import Login_validator
from services.requests_service.requests_auth.auth_service import login_usuario

from helper.error_hendler import raise_error  # 👈 padrão centralizado

logger = logging.getLogger(__name__)

from fastapi import HTTPException # 👈 Importante adicionar
# ... outros imports

def logar_usuario(db: Session, username: str, senha: str):
    try:
        # 1. Validação
        try:
            dto = Login_validator(username=username, senha=senha)
        except ValidationError as e:
            msg = e.errors()[0]['msg'].replace("Value error, ", "")
            raise_error(400, "Dados inválidos", msg)

        # 2. Login
        try:
            # O 'result' aqui já deve ser o dicionário com token, message e user
            result = login_usuario(db, dto.username, dto.senha)
            
            # RETORNO CORRETO: Apenas o conteúdo, sem "status" ou "response" extra
            return {
                "message": result.get("message", "Login realizado com sucesso"),
                "token": result.get("token"),
                "user": {  # 👈 A "caixinha" que estava faltando!
                    "id_usuario": result.get("id_usuario"),
                    "nome": result.get("nome"),
                    "email": result.get("email")
                }
            } 

        except HTTPException as http_e:
            # Se a service de login já lançou um 401, repassa direto
            raise http_e

        except Exception as e:
            logger.warning(f"Falha de login para usuário {username}: {str(e)}")
            raise_error(401, "Não autorizado", "Usuário ou senha incorretos")

    except HTTPException as http_e:
        # Garante que erros 400, 401, etc., subam sem virar 500
        raise http_e

    except Exception as e:
        logger.error(f"Erro crítico no login: {str(e)}", exc_info=True)
        raise_error(500, "Erro interno", "Não foi possível processar o login")