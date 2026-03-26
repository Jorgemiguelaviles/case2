from sqlalchemy.orm import Session
from models.partida import Partida
import uuid

def criar_partida(db: Session, id_usuario: str, dificuldade: str):
    # Converte o ID do usuário para bytes para o MySQL BINARY(16)
    id_user_bytes = uuid.UUID(id_usuario).bytes
    
    nova_partida = Partida(
        id_usuario=id_user_bytes,
        dificuldade=dificuldade,  # <--- ADICIONE ESTA LINHA
        max_rodada="10",          # Valor padrão inicial
        pontuacao_final=None,
        tempo_partida=None
    )
    
    db.add(nova_partida)
    db.commit()
    db.refresh(nova_partida)
    
    return nova_partida

