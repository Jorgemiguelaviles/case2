from sqlalchemy.orm import Session
from models.gabarito import Gabarito
import uuid


def to_bytes_uuid(value):
    if isinstance(value, bytes):
        return value

    return uuid.UUID(str(value)).bytes


def save_gabarito(db: Session, gabarito: list[str], id_partida):

    id_partida_bytes = to_bytes_uuid(id_partida)

    for index, cor in enumerate(gabarito, start=1):

        novo = Gabarito(
            id_partida=id_partida_bytes,
            posicao=str(index),
            cor=cor
        )

        db.add(novo)

    db.commit()

    return {"status": "ok"}


def get_gabarito_by_partida(db: Session, id_partida: str) -> list[str]:
    id_partida_bytes = to_bytes_uuid(id_partida)

    registros = (
        db.query(Gabarito)
        .filter(Gabarito.id_partida == id_partida_bytes)
        .order_by(Gabarito.posicao.asc())
        .all()
    )

    gabarito_lista = [reg.cor for reg in registros]

    return gabarito_lista