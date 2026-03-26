from sqlalchemy import desc, cast, Integer
from sqlalchemy.orm import Session
from models.partida import Partida
from models.usuario import Usuario

def obter_ranking_global(db: Session):
    top_10 = (
        db.query(Partida)
        .join(Usuario, Partida.id_usuario == Usuario.id_usuario)
        .order_by(desc(cast(Partida.pontuacao_final, Integer)))
        .limit(10)
        .all()
    )
    
    return top_10