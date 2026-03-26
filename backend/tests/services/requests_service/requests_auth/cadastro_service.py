from sqlalchemy.orm import Session
from models.usuario import Usuario
from tests.services.validators.login.test_valida_login import Login_validator

import uuid
import hashlib
from fastapi import HTTPException  # <- AQUI

from passlib.context import CryptContext

from services.requests_service.requests_auth.auth_service import create_access_token

pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def hash_senha(senha: str) -> str:
    return pwd_context.hash(senha)


def post_cadastrar_usuario(db: Session, dto: Login_validator, avatar_path: str):

    
    usuario_existente = db.query(Usuario).filter(Usuario.email == dto.email).first()

    usuario_existente = db.query(Usuario).filter(Usuario.nome == dto.username).first()

    if usuario_existente or usuario_existente:
        raise HTTPException(
            status_code=409,
            detail="Usuário já cadastrado"
        )

    novo_usuario = Usuario(
        id_usuario=uuid.uuid4().bytes,
        nome=dto.username,
        email=dto.email,
        senha=hash_senha(dto.senha),
        path_avatar=avatar_path
    )

    db.add(novo_usuario)
    db.commit()
    db.refresh(novo_usuario)

    return {
        "message": "Usuário cadastrado com sucesso",
        "id_usuario": str(uuid.UUID(bytes=novo_usuario.id_usuario)),
        "nome": novo_usuario.nome,
        "email": novo_usuario.email,
        "token": create_access_token(data={"sub": str(uuid.UUID(bytes=novo_usuario.id_usuario))})
    }