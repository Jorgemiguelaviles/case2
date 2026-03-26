import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from src.controller.controller_dashboard.controller_ranking import controller_ranking

@pytest.fixture
def db_session():
    """Cria um mock da sessão do banco de dados."""
    return MagicMock(spec=Session)

@patch("src.controller.controller_dashboard.controller_ranking.obter_ranking_global")
@patch("src.controller.controller_dashboard.controller_ranking.formatar_ranking_para_front")
def test_controller_ranking_sucesso(mock_formatar, mock_obter, db_session):
    """Deve retornar o ranking formatado com sucesso."""
    # Setup
    mock_obter.return_value = [{"id": 1, "username": "Jorge", "pontos": 100}]
    mock_formatar.return_value = [{"posicao": 1, "username": "Jorge", "pontuacao": 100}]
    
    # Execução
    resultado = controller_ranking(db_session)
    
    # Validação
    assert "ranking" in resultado
    assert resultado["ranking"][0]["username"] == "Jorge"
    mock_obter.assert_called_once_with(db_session)
    mock_formatar.assert_called_once()

@patch("src.controller.controller_dashboard.controller_ranking.obter_ranking_global")
def test_controller_ranking_vazio(mock_obter, db_session):
    """Deve retornar uma lista vazia se não houver dados no banco."""
    # Setup
    mock_obter.return_value = []
    
    # Execução
    resultado = controller_ranking(db_session)
    
    # Validação
    assert resultado == {"ranking": []}
    mock_obter.assert_called_once()

@patch("src.controller.controller_dashboard.controller_ranking.obter_ranking_global")
@patch("src.controller.controller_dashboard.controller_ranking.raise_error")
def test_controller_ranking_erro_banco(mock_raise, mock_obter, db_session):
    """Deve disparar raise_error se a busca no banco falhar."""
    # Setup
    mock_obter.side_effect = Exception("Erro de conexão")
    
    # Execução
    controller_ranking(db_session)
    
    # Validação
    mock_raise.assert_called_once_with(
        500, "Erro interno", "Não foi possível carregar o ranking no momento"
    )

@patch("src.controller.controller_dashboard.controller_ranking.obter_ranking_global")
@patch("src.controller.controller_dashboard.controller_ranking.formatar_ranking_para_front")
@patch("src.controller.controller_dashboard.controller_ranking.raise_error")
def test_controller_ranking_erro_formatacao(mock_raise, mock_formatar, mock_obter, db_session):
    """Deve disparar raise_error se a formatação dos dados falhar."""
    # Setup
    mock_obter.return_value = [{"data": "suja"}]
    mock_formatar.side_effect = Exception("Erro ao mapear campos")
    
    # Execução
    controller_ranking(db_session)
    
    # Validação
    mock_raise.assert_called_once_with(
        500, "Erro interno", "Falha ao processar os dados do ranking"
    )