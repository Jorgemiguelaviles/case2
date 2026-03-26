import pytest
from unittest.mock import MagicMock, patch
from src.helper.helper_db import get_db  # Ajuste o caminho do import

class TestGetDB:

    @patch("src.dependencies.SessionLocal")
    def test_get_db_lifecycle(self, mock_session_local):
        """
        Testa o ciclo de vida completo: abre conexão, 
        entrega a sessão e fecha ao final.
        """
        # --- ARRANGE ---
        mock_db_instance = MagicMock()
        mock_session_local.return_value = mock_db_instance

        # --- ACT ---
        # Como é um generator, usamos o next() ou um context manager
        generator = get_db()
        db_yielded = next(generator)

        # --- ASSERT ---
        # 1. Verifica se a sessão entregue é a instância mockada
        assert db_yielded == mock_db_instance
        
        # 2. Verifica se o close AINDA NÃO foi chamado (antes do generator terminar)
        mock_db_instance.close.assert_not_called()

        # 3. Finaliza o generator (simula o fim da requisição FastAPI)
        with pytest.raises(StopIteration):
            next(generator)

        # 4. Agora o close() deve ter sido chamado (bloco finally)
        mock_db_instance.close.assert_called_once()

    @patch("src.dependencies.SessionLocal")
    def test_get_db_closes_on_error(self, mock_session_local):
        """
        Testa se o db.close() é chamado mesmo se houver uma 
        exceção durante o uso da sessão.
        """
        # --- ARRANGE ---
        mock_db_instance = MagicMock()
        mock_session_local.return_value = mock_db_instance

        # --- ACT ---
        generator = get_db()
        next(generator) # Inicializa

        # Simula um erro ocorrendo dentro de uma rota que usa o db
        try:
            raise Exception("Erro interno na rota")
        except Exception:
            # O FastAPI normalmente encerra o generator aqui
            with pytest.raises(StopIteration):
                # .throw() simula a exceção sendo propagada para dentro do generator
                generator.throw(Exception("Erro na rota"))

        # --- ASSERT ---
        # Garante que, mesmo com erro, o close() foi executado pelo 'finally'
        mock_db_instance.close.assert_called_once()