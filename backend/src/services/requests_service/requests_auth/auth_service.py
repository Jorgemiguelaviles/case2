import uuid
from fastapi import HTTPException
from requests import Session
from models.usuario import Usuario
from passlib.context import CryptContext
from helper.validar_token import create_access_token


pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")



def login_usuario(db: Session, username: str, senha: str):
  

    usuario = db.query(Usuario).filter(
        (Usuario.email == username) | (Usuario.nome == username)
    ).first()

  


    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha inválidos"
        )
    
  

    # 🔥 AQUI está o segredo
    if not pwd_context.verify(senha, usuario.senha):
        raise HTTPException(
            status_code=401,
            detail="Usuário ou senha inválidos"
        )
    
    

    token = create_access_token(
        data={"sub": str(uuid.UUID(bytes=usuario.id_usuario))}
    )

    return {
        "message": "Login realizado com sucesso",
        "token": token,
        "id_usuario": str(uuid.UUID(bytes=usuario.id_usuario)),
        "nome": usuario.nome,
        "email": usuario.email
    }