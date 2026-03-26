from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.orm import relationship
import uuid

from config.database_config import Base


class Gabarito(Base):
    __tablename__ = "gabarito"

    __table_args__ = {'extend_existing': True}

    id_gabarito = Column(BINARY(16), primary_key=True, default=lambda: uuid.uuid4().bytes)
    id_partida = Column(BINARY(16), ForeignKey("partida.id_partida"), nullable=False)

    posicao = Column(String(2), nullable=False)
    cor = Column(String(36), nullable=False)

    partida = relationship("Partida", back_populates="gabarito")