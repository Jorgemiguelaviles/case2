import os
import unittest
from unittest.mock import patch, MagicMock
from urllib.parse import quote_plus

class TestDatabaseConfig(unittest.TestCase):

    @patch("database.create_engine")
    @patch("database.sessionmaker")
    @patch("database.load_dotenv")
    @patch.dict(os.environ, {
        "DB_USER": "test_user",
        "DB_PASSWORD": "p@ssword!",
        "DB_HOST": "localhost",
        "DB_PORT": "3306",
        "DB_NAME": "mastermind"
    })
    def test_database_initialization(self, mock_load_dotenv, mock_sessionmaker, mock_create_engine):
        """
        Testa se as configurações de banco de dados são lidas e 
        instanciadas corretamente a partir do env.
        """
        
        # Forçamos o reload do módulo para garantir que ele leia o dicionário mockado acima
        import importlib
        import config.database_config as database
        importlib.reload(database)

        # 1. Verificar se o load_dotenv foi chamado
        mock_load_dotenv.assert_called_once()

        # 2. Verificar se a URL foi montada corretamente (com a senha codificada)
        expected_password = quote_plus("p@ssword!")
        expected_url = f"mysql+pymysql://test_user:{expected_password}@localhost:3306/mastermind"
        
        self.assertEqual(database.DATABASE_URL, expected_url)

        # 3. Verificar se o create_engine foi chamado com a URL e echo=True
        mock_create_engine.assert_called_once_with(expected_url, echo=True)

        # 4. Verificar se o SessionLocal foi configurado corretamente
        mock_sessionmaker.assert_called_once_with(
            autocommit=False,
            autoflush=False,
            bind=database.engine
        )

        # 5. Verificar se a Base é uma instância de declarative_base
        self.assertTrue(hasattr(database.Base, "metadata"))

    def test_env_vars_presence(self):
        """Garante que as variáveis críticas não são None."""
        from config.database_config import DB_USER, DB_NAME
        self.assertIsNotNone(DB_USER)
        self.assertIsNotNone(DB_NAME)