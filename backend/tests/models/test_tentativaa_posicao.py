import pytest
import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.tentativa_posicao import TentativasPosicao  # Ajuste o caminho
from src.config.database_config import Base

class TestTentativasPosicaoModel:

    @pytest.fixture(autouse=True)
    def setup_db(self):
        """Setup de banco em memória para validar a unidade atômica da jogada."""
        self.engine = create_engine("sqlite:///:memory:")
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)
        self.db = self.Session()
        yield
        self.db.close()

    def test_criar_tentativa_sucesso(self):
        """Testa se a cor e a posição são salvas corretamente vinculadas a uma rodada."""
        id_rodada_fake = uuid.uuid4().bytes
        
        nova_tentativa = TentativasPosicao(
            id_rodada=id_rodada_fake,
            posicao="0",
            cor="#00FF00" # Verde
        )
        
        self.db.add(nova_tentativa)
        self.db.commit()

        # Assertions
        assert nova_tentativa.id_tentativa is not None
        assert len(nova_tentativa.id_tentativa) == 16
        assert nova_tentativa.posicao == "0"
        assert nova_tentativa.cor == "#00FF00"
        assert nova_tentativa.id_rodada == id_rodada_fake

    def test_tentativa_id_unico(self):
        """Garante que o gerador de UUID está funcionando para cada pino inserido."""
        t1 = TentativasPosicao(id_rodada=uuid.uuid4().bytes, posicao="1", cor="red")
        t2 = TentativasPosicao(id_rodada=uuid.uuid4().bytes, posicao="2", cor="blue")
        
        assert t1.id_tentativa != t2.id_tentativa

    def test_relacionamento_pai_rodada(self):
        """Valida se o mapeamento de volta para a Rodada está correto."""
        mapper = TentativasPosicao.__mapper__
        
        assert "rodada" in mapper.relationships
        rel = mapper.relationships["rodada"]
        
        # Como o pino pertence a UMA rodada específica:
        assert rel.uselist is False 
        assert rel.back_populates == "tentativas"

    def test_campos_obrigatorios(self):
        """Verifica se o banco impede a inserção sem cor ou posição."""
        from sqlalchemy.exc import IntegrityError
        
        tentativa_incompleta = TentativasPosicao(
            id_rodada=uuid.uuid4().bytes
            # Faltando cor e posicao
        )
        
        self.db.add(tentativa_incompleta)
        with pytest.raises(IntegrityError):
            self.db.commit()