import pytest
import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.rodada import Rodada  # Ajuste o caminho conforme seu projeto
from src.config.database_config import Base

class TestRodadaModel:

    @pytest.fixture(autouse=True)
    def setup_db(self):
        """Setup de banco em memória para testar o mapeamento da Rodada."""
        self.engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.db = self.Session()
        yield
        self.db.close()

    def test_criar_rodada_sucesso(self):
        """Testa se a rodada é persistida com os feedbacks de pretos e brancos."""
        id_partida_fake = uuid.uuid4().bytes
        
        nova_rodada = Rodada(
            id_partida=id_partida_fake,
            pretos="2",
            brancos="1",
            n_rodada="1"
        )
        
        self.db.add(nova_rodada)
        self.db.commit()

        # Assertions de sanidade
        assert nova_rodada.id_rodada is not None
        assert len(nova_rodada.id_rodada) == 16
        assert nova_rodada.pretos == "2"
        assert nova_rodada.brancos == "1"
        assert nova_rodada.n_rodada == "1"
        assert nova_rodada.id_partida == id_partida_fake

    def test_rodada_obrigatoriedade_campos(self):
        """Garante que não se cria rodada sem os dados básicos de feedback."""
        from sqlalchemy.exc import IntegrityError
        
        # Tentativa sem n_rodada (que é nullable=False)
        rodada_invalida = Rodada(
            id_partida=uuid.uuid4().bytes,
            pretos="0",
            brancos="0"
            # n_rodada faltando
        )
        
        self.db.add(rodada_invalida)
        with pytest.raises(IntegrityError):
            self.db.commit()

    def test_relacionamentos_rodada_config(self):
        """Verifica se os relacionamentos (Partida e Tentativas) estão mapeados."""
        mapper = Rodada.__mapper__
        
        # Relacionamento com o Pai (Partida)
        assert "partida" in mapper.relationships
        assert mapper.relationships["partida"].back_populates == "rodada"
        
        # Relacionamento com os Filhos (TentativasPosicao)
        assert "tentativas" in mapper.relationships
        # Como uma rodada tem vários pinos (tentativas), uselist deve ser True
        assert mapper.relationships["tentativas"].uselist is True
        assert mapper.relationships["tentativas"].back_populates == "rodada"