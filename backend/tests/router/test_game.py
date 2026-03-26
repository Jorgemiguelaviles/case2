import pytest
from fastapi.testclient import TestClient
from fastapi import FastAPI
from unittest.mock import MagicMock, patch

# Ajuste os imports para os caminhos reais do seu projeto
from src.main import app # Ou onde você importa o game_routers originalmente
from src.helper.helper_db import get_db

client = TestClient(app)

class TestGameRouters:

    @pytest.fixture
    def mock_db(self):
        """Cria um mock da sessão do banco de dados."""
        return MagicMock()

    @patch("src.controller.controller_game.controller_recupera_dados.controller_recupera_dados")
    def test_dados_usuario_sucesso(self, mock_recupera, mock_db):
        # Configura o retorno do controller
        mock_recupera.return_value = {"nome": "Jorge", "primeira_vez": False}
        
        # Override da dependência do banco
        app.dependency_overrides[get_db] = lambda: mock_db
        
        response = client.get("/dados_basicos_usuario", params={"id": "user-123"})
        
        assert response.status_code == 200
        assert response.json()["response"]["nome"] == "Jorge"
        
        # Limpa o override após o teste
        app.dependency_overrides.clear()

    @patch("src.controller.controller_game.controller_novo_jogo.controller_novo_jogo")
    def test_novo_jogo_sucesso(self, mock_novo_jogo, mock_db):
        mock_novo_jogo.return_value = {"id_partida": "partida-uuid", "n_de_espacos": 4}
        app.dependency_overrides[get_db] = lambda: mock_db
        
        # Enviando como FORM DATA
        payload = {
            "id_usuario": "user-123",
            "dificuldade": "facil"
        }
        response = client.post("/novo_jogo", data=payload)
        
        assert response.status_code == 200
        assert response.json()["response"]["id_partida"] == "partida-uuid"
        app.dependency_overrides.clear()

    @patch("src.controller.controller_game.controller_avalia_tentativa.controller_avalia_tentativa")
    def test_jogada_sucesso(self, mock_avalia, mock_db):
        mock_avalia.return_value = {"pretos": 1, "brancos": 2}
        app.dependency_overrides[get_db] = lambda: mock_db
        
        payload = {
            "id_partida": "partida-123",
            "tentativa": "red,blue,green"
        }
        response = client.post("/validar_tentativa", data=payload)
        
        assert response.status_code == 200
        assert response.json()["response"]["pretos"] == 1
        app.dependency_overrides.clear()

    @patch("src.controller.controller_game.controller_resultado.controller_resultado")
    def test_resultado_partida_sucesso(self, mock_resultado, mock_db):
        mock_resultado.return_value = {"resumo_partida": {"pontuacao": 1000}}
        app.dependency_overrides[get_db] = lambda: mock_db
        
        payload = {
            "id_partida": "partida-123",
            "dificuldade": "facil",
            "tempo_partida": 60,
            "venceu": "true",
            "historico_tentativas": "[]",
            "historico_feedback": "[]"
        }
        response = client.post("/resultado_partida", data=payload)
        
        assert response.status_code == 200
        assert response.json()["response"]["resumo_partida"]["pontuacao"] == 1000
        app.dependency_overrides.clear()