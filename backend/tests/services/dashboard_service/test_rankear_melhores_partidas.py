import pytest
from unittest.mock import MagicMock, patch
from src.services.dashboard_service.formatar_para_angular import formatar_ranking_para_front

@pytest.fixture
def mock_ranking_data():
    """Simula uma lista de objetos vindos do banco de dados."""
    # Partida 1: Com usuário e avatar
    p1 = MagicMock()
    p1.usuario.nome = "Jorge"
    p1.usuario.path_avatar = "caminho/foto.png"
    p1.pontuacao_final = 1500.50
    
    # Partida 2: Sem usuário (Jogador Misterioso)
    p2 = MagicMock()
    p2.usuario = None
    p2.pontuacao_final = None
    
    return [p1, p2]

@patch("services.dashboard_service.formatar_para_angular.carregar_imagem_base64")
def test_formatar_ranking_sucesso(mock_base64, mock_ranking_data):
    """Deve formatar corretamente os dados para o ranking, incluindo posição e fallback."""
    # Setup
    mock_base64.return_value = "data:image/png;base64,abc123"
    
    # Execução
    resultado = formatar_ranking_para_front(mock_ranking_data)
    
    # Validações - Registro 1 (Jorge)
    assert len(resultado) == 2
    assert resultado[0]["posicao"] == 1
    assert resultado[0]["username"] == "Jorge"
    assert resultado[0]["pontuacao"] == 1500  # Int de 1500.50
    assert resultado[0]["avatar"] == "data:image/png;base64,abc123"
    
    # Validações - Registro 2 (Misterioso)
    assert resultado[1]["posicao"] == 2
    assert resultado[1]["username"] == "Jogador Misterioso"
    assert resultado[1]["pontuacao"] == 0
    assert resultado[1]["avatar"] == "" # Sem path, sem base64

@patch("services.dashboard_service.formatar_para_angular.carregar_imagem_base64")
def test_formatar_ranking_lista_vazia(mock_base64):
    """Deve retornar uma lista vazia se não houver dados."""
    resultado = formatar_ranking_para_front([])
    assert resultado == []
    mock_base64.assert_not_called()