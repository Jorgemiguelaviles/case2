from sqlalchemy import Column, String, TIMESTAMP, func
from sqlalchemy.dialects.mysql import BINARY
from sqlalchemy.orm import relationship
import uuid

from config.database_config import Base



class Usuario(Base):
    __tablename__ = "usuario"

    __table_args__ = {'extend_existing': True}

    id_usuario = Column(BINARY(16), primary_key=True, default=lambda: uuid.uuid4().bytes)
    nome = Column(String(36), nullable=False)
    email = Column(String(36), nullable=False)
    senha = Column(String(255), nullable=False)
    data_criacao = Column(TIMESTAMP, server_default=func.current_timestamp())
    path_avatar = Column(String(255), nullable=True)

    partidas = relationship("Partida", back_populates="usuario")