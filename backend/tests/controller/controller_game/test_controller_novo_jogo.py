import pytest
import uuid
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session

# Ajuste o import para o caminho real onde a função controller_novo_jogo reside
from src.controller.controller_game.controller_novo_jogo import controller_novo_jogo 

class TestControllerNovoJogo:

    @patch("src.controller.controller_game.controller_novo_jogo.DificuldadeValidator")
    @patch("src.controller.controller_game.controller_novo_jogo.avalia_dificuldade_quantidades")
    @patch("src.controller.controller_game.controller_novo_jogo.gerar_cores_distintas")
    @patch("src.controller.controller_game.controller_novo_jogo.criar_partida")
    @patch("src.controller.controller_game.controller_novo_jogo.gerador_gabarito")
    @patch("src.controller.controller_game.controller_novo_jogo.save_gabarito")
    def test_controller_novo_jogo_sucesso(
        self,
        mock_save_gabarito,
        mock_gerador_gabarito,
        mock_criar_partida,
        mock_gerar_cores,
        mock_avalia_dificuldade,
        mock_validator_class
    ):
        """
        Testa a criação de um novo jogo garantindo que a dificuldade
        define as cores e o gabarito é salvo corretamente.
        """
        # --- ARRANGE ---
        db = MagicMock(spec=Session)
        id_usuario = "user-123"
        dificuldade_input = "facil"
        
        # 1. Mock do Validador
        mock_dto = MagicMock()
        mock_dto.dificuldade = "facil"
        mock_validator_class.return_value = mock_dto

        # 2. Mock das configurações de dificuldade
        mock_avalia_dificuldade.return_value = {
            'n_de_cores': 6,
            'n_de_espacos': 4
        }

        # 3. Mock das cores geradas
        cores_mockadas = ["#FF0000", "#00FF00", "#0000FF"]
        mock_gerar_cores.return_value = cores_mockadas

        # 4. Mock da Partida Criada (Simulando UUID em bytes como o MySQL faz)
        fake_uuid_bytes = uuid.uuid4().bytes
        mock_partida = MagicMock()
        mock_partida.id_partida = fake_uuid_bytes
        mock_criar_partida.return_value = mock_partida

        # 5. Mock do Gabarito Gerado
        gabarito_mockado = ["#FF0000", "#FF0000", "#00FF00", "#0000FF"]
        mock_gerador_gabarito.return_value = gabarito_mockado

        # --- ACT ---
        resultado = controller_novo_jogo(db, id_usuario, dificuldade_input)

        # --- ASSERT (100% Cobertura) ---
        
        # Verifica se validou a dificuldade correta
        mock_validator_class.assert_called_once_with(dificuldade=dificuldade_input)
        
        # Verifica se buscou as quantidades baseadas no nível validado
        mock_avalia_dificuldade.assert_called_once_with("facil")
        
        # Verifica se gerou o número correto de cores
        mock_gerar_cores.assert_called_once_with(6)
        
        # Verifica se a partida foi criada para o usuário correto
        mock_criar_partida.assert_called_once_with(db, id_usuario)
        
        # Verifica se o gabarito foi gerado com as cores e espaços corretos
        mock_gerador_gabarito.assert_called_once_with(6, 4, cores_mockadas)
        
        # Verifica se o gabarito foi salvo no banco vinculado à partida
        mock_save_gabarito.assert_called_once_with(db, gabarito_mockado, fake_uuid_bytes)

        # Validação do Retorno Final
        assert resultado['n_de_espacos'] == 4
        assert resultado['lista_cores'] == cores_mockadas
        # Verifica se o UUID foi convertido de bytes para string corretamente no retorno
        assert resultado['id_partida'] == str(uuid.UUID(bytes=fake_uuid_bytes))

    @patch("src.controller.controller_game.controller_novo_jogo.DificuldadeValidator")
    def test_controller_novo_jogo_erro_validacao(self, mock_validator_class):
        """Testa se o erro de dificuldade inválida interrompe o fluxo."""
        mock_validator_class.side_effect = ValueError("Dificuldade inexistente")
        
        with pytest.raises(ValueError, match="Dificuldade inexistente"):
            controller_novo_jogo(MagicMock(), "user-id", "hardcore")