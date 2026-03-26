from requests import Session
from fastapi import HTTPException
from models.partida  import Partida
import uuid

def usuario_possui_partidas(db: Session,id:str):

    try:
        user_id = uuid.UUID(id).bytes
    except ValueError:
        return {"erro": "ID inválido"}

    n_partidas = db.query(Partida).filter(
        Partida.id_usuario == user_id
    ).first()


    if not n_partidas:
        return True
    
        
    
    else: 
        return False
