import pytest
import uuid
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from src.models.gabarito import Gabarito 
from src.config.database_config import Base

class TestGabaritoModel:

    @pytest.fixture(autouse=True)
    def setup_db(self):
        """Configura um banco SQLite em memória limpando metadados anteriores."""
        # Cria o engine para cada teste para isolamento total
        engine = create_engine("sqlite:///:memory:")
        
        # O SEGREDO: Se as tabelas já foram definidas na Base (por outros testes),
        # create_all apenas as cria no novo engine SQLite sem tentar redefinir a classe.
        Base.metadata.create_all(engine)
        
        Session = sessionmaker(bind=engine)
        self.db = Session()
        
        yield
        
        self.db.close()
        engine.dispose()

    def test_criar_gabarito_sucesso(self):
        """Testa se o modelo salva corretamente e gera o UUID automático."""
        id_partida_fake = uuid.uuid4().bytes
        
        novo_gabarito = Gabarito(
            id_partida=id_partida_fake,
            posicao="0",
            cor="#FF0000"
        )
        
        self.db.add(novo_gabarito)
        self.db.commit()

        # Força o refresh para garantir que os dados vieram do banco
        self.db.refresh(novo_gabarito)

        assert novo_gabarito.id_gabarito is not None
        assert len(novo_gabarito.id_gabarito) == 16 
        assert novo_gabarito.posicao == "0"
        assert novo_gabarito.cor == "#FF0000"

    def test_gabarito_default_uuid(self):
        """Garante que cada novo Gabarito ganha um ID único via lambda."""
        g1 = Gabarito(id_partida=uuid.uuid4().bytes, posicao="1", cor="blue")
        g2 = Gabarito(id_partida=uuid.uuid4().bytes, posicao="2", cor="red")
        
        # Precisamos adicionar ao banco para o default ser gerado
        self.db.add(g1)
        self.db.add(g2)
        self.db.flush() 
        
        assert g1.id_gabarito != g2.id_gabarito

    def test_gabarito_relacionamento_config(self):
        """Verifica se as propriedades de relacionamento estão definidas."""
        assert "partida" in Gabarito.__mapper__.relationships
        rel = Gabarito.__mapper__.relationships["partida"]
        assert rel.back_populates == "gabarito"