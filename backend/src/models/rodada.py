from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.orm import relationship
import uuid

from config.database_config import Base


class Rodada(Base):
    __tablename__ = "rodada"

    __table_args__ = {'extend_existing': True}

    id_rodada = Column(BINARY(16), primary_key=True, default=lambda: uuid.uuid4().bytes)
    id_partida = Column(BINARY(16), ForeignKey("partida.id_partida"), nullable=False)

    pretos = Column(String(36), nullable=False)
    brancos = Column(String(36), nullable=False)
    n_rodada = Column(String(36), nullable=False)

    partida = relationship("Partida", back_populates="rodada")
    tentativas = relationship("TentativasPosicao", back_populates="rodada")