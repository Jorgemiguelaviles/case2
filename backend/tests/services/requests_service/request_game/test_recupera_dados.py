import uuid
from sqlalchemy.orm import Session
from models.usuario import Usuario


def recupera_dados(db: Session, id: str):

    try:
        user_id = uuid.UUID(id).bytes
    except ValueError:
        return {"erro": "ID inválido"}

    dados_usuario = db.query(Usuario).filter(
        Usuario.id_usuario == user_id
    ).first()

    return {
        'nome': dados_usuario.nome if dados_usuario else None
    }