import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session

# Ajuste o import para o caminho real do seu arquivo
from src.controller.controller_game.controller_avalia_tentativa import controller_avalia_tentativa 

class TestControllerAvaliaTentativa:

    @patch("src.controller.controller_game.controller_avalia_tentativa.formatar_tentativa_lista")
    @patch("src.controller.controller_game.controller_avalia_tentativa.CorValidator")
    @patch("src.controller.controller_game.controller_avalia_tentativa.get_gabarito_by_partida")
    @patch("src.controller.controller_game.controller_avalia_tentativa.avalia_tentativa")
    def test_controller_avalia_tentativa_sucesso(
        self, 
        mock_avalia, 
        mock_get_gabarito, 
        mock_validator_class, 
        mock_formatar
    ):
        """
        Testa se o controller orquestra corretamente a formatação, 
        validação, busca de gabarito e avaliação.
        """
        # --- ARRANGE (Configuração) ---
        db = MagicMock(spec=Session)
        tentativa_raw = "vermelho,azul,verde,amarelo"
        id_partida = "fake-uuid"
        
        # 1. Mock da formatação (String -> Lista)
        lista_mockada = ["vermelho", "azul", "verde", "amarelo"]
        mock_formatar.return_value = lista_mockada
        
        # 2. Mock do DTO Validator (Pydantic root)
        mock_dto = MagicMock()
        mock_dto.root = lista_mockada
        mock_validator_class.return_value = mock_dto
        
        # 3. Mock do Gabarito vindo do banco
        gabarito_mockado = ["vermelho", "preto", "verde", "branco"]
        mock_get_gabarito.return_value = gabarito_mockado
        
        # 4. Mock do resultado final da lógica Mastermind
        resultado_esperado = {"pretos": 2, "brancos": 0}
        mock_avalia.return_value = resultado_esperado

        # --- ACT (Execução) ---
        resultado = controller_avalia_tentativa(db, tentativa_raw, id_partida)

        # --- ASSERT (Verificação de 100% de cobertura) ---
        
        # Verifica se formatou a string corretamente
        mock_formatar.assert_called_once_with(tentativa_raw)
        
        # Verifica se passou a lista para o Validador
        mock_validator_class.assert_called_once_with(root=lista_mockada)
        
        # Verifica se buscou o gabarito no banco usando o ID correto
        mock_get_gabarito.assert_called_once_with(db, id_partida)
        
        # Verifica se a função de avaliação recebeu a lista validada e o gabarito do banco
        mock_avalia.assert_called_once_with(lista_mockada, gabarito_mockado)
        
        # Verifica se o retorno final é o objeto de avaliação
        assert resultado == resultado_esperado

    @patch("src.controller.controller_game.controller_avalia_tentativa.CorValidator")
    @patch("src.controller.controller_game.controller_avalia_tentativa.formatar_tentativa_lista")
    def test_controller_avalia_tentativa_erro_validacao(self, mock_formatar, mock_validator_class):
        """
        Garante cobertura caso o validador de cores lance uma exceção.
        """
        # Arrange
        mock_formatar.return_value = ["cor_invalida"]
        mock_validator_class.side_effect = ValueError("Cor não permitida")
        
        # Act & Assert
        with pytest.raises(ValueError, match="Cor não permitida"):
            controller_avalia_tentativa(MagicMock(), "string_invalida", "id")