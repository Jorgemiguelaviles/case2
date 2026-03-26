import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session

# Ajuste o import para o caminho real onde a função reside
from src.controller.controller_game.controller_recupera_dados import controller_recupera_dados 

class TestControllerRecuperaDados:

    @patch("src.controller.controller_game.controller_recupera_dados.recupera_dados")
    @patch("src.controller.controller_game.controller_recupera_dados.usuario_possui_partidas")
    def test_controller_recupera_dados_sucesso(self, mock_possui_partidas, mock_recupera):
        """
        Testa se o controller retorna o nome do usuário e a flag de primeira vez
        corretamente, integrando os dois serviços.
        """
        # --- ARRANGE (Configuração) ---
        db = MagicMock(spec=Session)
        id_usuario = "uuid-teste-123"
        
        # Mock do nome do usuário
        mock_recupera.return_value = "Jorge Silva"
        
        # Mock da verificação de partidas (True significa que já jogou, False é primeira vez)
        # Vamos testar o cenário onde é a primeira vez (False)
        mock_possui_partidas.return_value = False

        # --- ACT (Execução) ---
        resultado = controller_recupera_dados(db, id_usuario)

        # --- ASSERT (Verificação) ---
        
        # 1. Verifica se a função de buscar nome foi chamada com os parâmetros certos
        mock_recupera.assert_called_once_with(db, id_usuario)
        
        # 2. Verifica se a função de checar partidas foi chamada com os parâmetros certos
        mock_possui_partidas.assert_called_once_with(db, id_usuario)
        
        # 3. Verifica a estrutura e os valores do dicionário de retorno
        assert isinstance(resultado, dict)
        assert resultado['nome'] == "Jorge Silva"
        assert resultado['primeira_vez'] is False
        assert list(resultado.keys()) == ['nome', 'primeira_vez']

    @patch("src.controller.controller_game.controller_recupera_dados.recupera_dados")
    @patch("src.controller.controller_game.controller_recupera_dados.usuario_possui_partidas")
    def test_controller_recupera_dados_usuario_veterano(self, mock_possui_partidas, mock_recupera):
        """
        Testa o cenário onde o usuário já possui partidas (primeira_vez: True).
        """
        # Arrange
        db = MagicMock(spec=Session)
        mock_recupera.return_value = "Jorge Silva"
        mock_possui_partidas.return_value = True

        # Act
        resultado = controller_recupera_dados(db, "id-qualquer")

        # Assert
        assert resultado['primeira_vez'] is True