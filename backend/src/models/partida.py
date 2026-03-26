from sqlalchemy import Column, String, ForeignKey, TIMESTAMP
from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.orm import relationship
import uuid

from config.database_config import Base


class Partida(Base):
    __tablename__ = "partida"

    __table_args__ = {'extend_existing': True}

    id_partida = Column(BINARY(16), primary_key=True, default=lambda: uuid.uuid4().bytes)
    id_usuario = Column(BINARY(16), ForeignKey("usuario.id_usuario"), nullable=False)

    tempo_partida = Column(TIMESTAMP, nullable=True)
    pontuacao_final = Column(String(36), nullable=True)
    max_rodada = Column(String(36), nullable=False)
    dificuldade = Column(String(36), nullable=True)

    usuario = relationship("Usuario", back_populates="partidas")
    gabarito = relationship("Gabarito", uselist=False, back_populates="partida")
    rodada = relationship("Rodada", uselist=False, back_populates="partida")