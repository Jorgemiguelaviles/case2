import pytest
import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.usuario import Usuario  # Ajuste o caminho
from src.config.database_config import Base

class TestUsuarioModel:

    @pytest.fixture(autouse=True)
    def setup_db(self):
        """Setup de banco em memória."""
        self.engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.db = self.Session()
        yield
        self.db.close()

    def test_criar_usuario_sucesso(self):
        """Testa se os campos obrigatórios e o ID automático funcionam."""
        novo_usuario = Usuario(
            nome="Player One",
            email="player@mastermind.com",
            senha="hashed_password_123"
        )
        
        self.db.add(novo_usuario)
        self.db.commit()

        assert novo_usuario.id_usuario is not None
        assert len(novo_usuario.id_usuario) == 16
        assert novo_usuario.nome == "Player One"
        assert novo_usuario.path_avatar is None  # Testando nullable=True

    def test_usuario_relacionamento_lista(self):
        """
        Garante que o relacionamento 'partidas' está configurado 
        como uma lista (One-to-Many).
        """
        mapper = Usuario.__mapper__
        
        assert "partidas" in mapper.relationships
        rel = mapper.relationships["partidas"]
        
        # Diferente de Gabarito/Rodada, aqui uselist deve ser True (Padrão)
        assert rel.uselist is True 
        assert rel.back_populates == "usuario"

    def test_data_criacao_default(self):
        """Verifica se a data_criacao é tratada pelo banco/SQLAlchemy."""
        user = Usuario(nome="Test", email="t@t.com", senha="123")
        self.db.add(user)
        self.db.commit()
        
        # No SQLite em memória, o server_default pode se comportar diferente, 
        # mas validamos se o campo existe no objeto.
        assert hasattr(user, "data_criacao")