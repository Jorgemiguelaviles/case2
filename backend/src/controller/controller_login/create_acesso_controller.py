import logging
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from pydantic import ValidationError
from fastapi import UploadFile, HTTPException # 👈 Importante!

from services.requests_service.requests_auth.cadastro_service import post_cadastrar_usuario
from services.validators.login.valida_files import validar_avatar
from services.login_service.avatar_service import salvar_avatar
from services.validators.login.valida_login_create import Login_create_validator
from helper.error_hendler import raise_error 

logger = logging.getLogger(__name__)

def cadastrar_usuario(db: Session, username: str, email: str, senha: str, avatar: UploadFile = None):
    # 1. Validação de Dados (Pydantic)
    try:
        dto = Login_create_validator(username=username, email=email, senha=senha)
    except ValidationError as e:
        msg = e.errors()[0]['msg'].replace("Value error, ", "")
        raise_error(400, "Dados inválidos", msg)

    # 2. Avatar (Opcional)
    name_avatar = None
    if avatar:
        try:
            validar_avatar(avatar)
            name_avatar = salvar_avatar(avatar)
        except HTTPException as http_e: # Se a validação do avatar já lançar HTTP, repassa
            raise http_e
        except Exception as e:
            logger.warning(f"Erro ao processar avatar: {str(e)}")
            raise_error(400, "Arquivo inválido", "Falha ao processar a imagem do avatar")

    # 3. Persistência e Regras de Negócio
    try:
        result = post_cadastrar_usuario(db, dto, name_avatar)
        return result # O Router já cuida do status 201 e do wrap {"response": ...}

    except HTTPException as http_e:
        # 👈 ESSA É A CHAVE: Se a service lançar 409, ela para aqui e sai direto para o cliente!
        raise http_e

    except IntegrityError:
        # Caso o banco de dados barre por Unique Constraint (segurança extra)
        raise_error(409, "Conflito de dados", "Usuário ou e-mail já estão em uso")

    except Exception as e:
        logger.error(f"Erro inesperado no cadastro: {str(e)}", exc_info=True)
        raise_error(500, "Erro ao cadastrar", "Falha técnica interna ao concluir o cadastro")