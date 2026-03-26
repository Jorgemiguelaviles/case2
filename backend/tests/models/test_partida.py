import pytest
import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.partida import Partida  # Ajuste o caminho conforme sua estrutura
from src.config.database_config import Base

class TestPartidaModel:

    @pytest.fixture(autouse=True)
    def setup_db(self):
        """Setup de banco em memória para testes de mapeamento."""
        self.engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.db = self.Session()
        yield
        self.db.close()

    def test_criar_partida_sucesso(self):
        """Testa a persistência básica e geração de UUID."""
        id_usuario_fake = uuid.uuid4().bytes
        
        nova_partida = Partida(
            id_usuario=id_usuario_fake,
            max_rodada="10",
            pontuacao_final="500"
        )
        
        self.db.add(nova_partida)
        self.db.commit()

        # Assertions
        assert nova_partida.id_partida is not None
        assert len(nova_partida.id_partida) == 16
        assert nova_partida.id_usuario == id_usuario_fake
        assert nova_partida.max_rodada == "10"
        assert nova_partida.tempo_partida is None  # Testando o nullable=True

    def test_partida_campos_opcionais(self):
        """Garante que a partida pode ser criada sem pontuação inicial."""
        partida = Partida(
            id_usuario=uuid.uuid4().bytes,
            max_rodada="8"
        )
        self.db.add(partida)
        self.db.commit()
        
        assert partida.pontuacao_final is None
        assert partida.max_rodada == "8"

    def test_relacionamentos_configuracao(self):
        """
        Valida se as definições de relacionamento (back_populates e uselist)
        estão mapeadas corretamente no SQLAlchemy.
        """
        mapper = Partida.__mapper__
        
        # Testando relacionamento com Usuario
        assert "usuario" in mapper.relationships
        assert mapper.relationships["usuario"].back_populates == "partidas"

        # Testando Gabarito (One-to-One)
        assert "gabarito" in mapper.relationships
        assert mapper.relationships["gabarito"].uselist is False # Garante o uselist=False
        assert mapper.relationships["gabarito"].back_populates == "partida"

        # Testando Rodada (One-to-One)
        assert "rodada" in mapper.relationships
        assert mapper.relationships["rodada"].uselist is False