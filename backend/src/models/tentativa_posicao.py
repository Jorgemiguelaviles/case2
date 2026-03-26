from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.orm import relationship
import uuid

from config.database_config import Base


class TentativasPosicao(Base):
    __tablename__ = "tentativas_posicao"

    __table_args__ = {'extend_existing': True}

    id_tentativa = Column(BINARY(16), primary_key=True, default=lambda: uuid.uuid4().bytes)
    id_rodada = Column(BINARY(16), ForeignKey("rodada.id_rodada"), nullable=False)

    posicao = Column(String(2), nullable=False)
    cor = Column(String(36), nullable=False)

    rodada = relationship("Rodada", back_populates="tentativas")