import pytest
import uuid
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session

# Ajuste o import para o caminho real onde a função reside
from src.controller.controller_game.controller_resultado import controller_resultado 

class TestControllerResultado:

    @patch("src.controller.game_controller.ResultadoPartidaValidator")
    @patch("src.controller.game_controller.gerar_pontuacao")
    @patch("src.controller.game_controller.salvar_resultado_completo_db")
    def test_controller_resultado_sucesso(
        self, 
        mock_salvar_db, 
        mock_gerar_pontos, 
        mock_validator_class
    ):
        """
        Testa o fluxo completo de finalização de partida, 
        validação, pontuação e retorno formatado.
        """
        # --- ARRANGE (Configuração) ---
        db = MagicMock(spec=Session)
        id_partida_str = str(uuid.uuid4())
        fake_uuid_bytes = uuid.UUID(id_partida_str).bytes
        
        # 1. Mock do Validador (Simulando o Pydantic limpando os dados)
        mock_dados = MagicMock()
        mock_dados.historico_tentativas = [["red", "blue"], ["green", "yellow"]] # len = 2
        mock_dados.venceu = True
        mock_dados.tempo_partida = 120
        mock_dados.dificuldade = "medio"
        mock_validator_class.return_value = mock_dados

        # 2. Mock da Pontuação Gerada
        mock_gerar_pontos.return_value = 1500

        # 3. Mock do Objeto Partida (simulando o modelo SQLAlchemy)
        mock_partida = MagicMock()
        mock_partida.id_partida = fake_uuid_bytes
        mock_partida.pontuacao_final = "1500"
        mock_partida.tempo_partida = "00:02:00"
        mock_partida.max_rodada = "2"
        
        mock_salvar_db.return_value = {"partida": mock_partida}

        # --- ACT (Execução) ---
        resultado = controller_resultado(
            id_partida=id_partida_str,
            dificuldade="medio",
            tempo_partida=120,
            venceu="true",
            historico_tentativas="[]",
            historico_feedback="[]",
            db=db
        )

        # --- ASSERT (Cobertura 100%) ---
        
        # Verifica se o validador foi instanciado com os inputs brutos
        mock_validator_class.assert_called_once()
        
        # Verifica se a pontuação foi calculada com os dados extraídos do validador
        mock_gerar_pontos.assert_called_once_with(
            qtd_tentativas=2,
            foi_vitoria=True,
            tempo_partida=120,
            dificuldade="medio"
        )
        
        # Verifica se a persistência recebeu o DB, os dados validados e os pontos
        mock_salvar_db.assert_called_once_with(db, mock_dados, 1500)

        # Verifica a formatação do retorno para o Angular
        assert resultado["resumo_partida"]["id"] == id_partida_str
        assert resultado["resumo_partida"]["pontuacao"] == "1500"
        assert resultado["resumo_partida"]["rodadas_totais"] == "2"

    @patch("src.controller.game_controller.ResultadoPartidaValidator")
    def test_controller_resultado_erro_validacao(self, mock_validator_class):
        """Testa se erros de validação (ex: UUID inválido) interrompem o processo."""
        mock_validator_class.side_effect = ValueError("Dados da partida corrompidos")
        
        with pytest.raises(ValueError, match="Dados da partida corrompidos"):
            controller_resultado(
                "id-invalido", "facil", 10, "true", "", "", MagicMock()
            )