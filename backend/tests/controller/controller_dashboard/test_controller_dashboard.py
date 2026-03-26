import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from pydantic import ValidationError

from src.controller.controller_dashboard.controller_dashboard import controller_dashboard

@pytest.fixture
def db_session():
    return MagicMock(spec=Session)

@pytest.fixture
def mock_dto():
    dto = MagicMock()
    dto.data_inicio = "2026-01-01"
    dto.data_fim = "2026-03-25"
    return dto

@patch("src.controller.controller_dashboard.controller_dashboard.DashboardRequestValidator")
@patch("src.controller.controller_dashboard.controller_dashboard.verificar_label_tempo")
@patch("src.controller.controller_dashboard.controller_dashboard.gerar_dados_tempo")
@patch("src.controller.controller_dashboard.controller_dashboard.gerar_dados_barra")
@patch("src.controller.controller_dashboard.controller_dashboard.gerar_dados_pizza")
def test_controller_dashboard_sucesso(
    mock_pizza, mock_barra, mock_tempo, mock_label, mock_validator, db_session, mock_dto
):
    """Deve retornar os dados do dashboard formatados corretamente."""
    # Setup
    mock_validator.return_value = mock_dto
    mock_label.return_value = ["Jan", "Fev", "Mar"]
    mock_tempo.return_value = {"labels": [], "datasets": []}
    mock_barra.return_value = {"data": [1, 2, 3]}
    mock_pizza.return_value = {"labels": ["Vitoria", "Derrota"], "data": [10, 5]}

    # Execução
    resultado = controller_dashboard(
        tipo_filtro="mensal",
        db=db_session,
        id_user_request="user123"
    )

    # Validação
    assert resultado["status"] == "success"
    assert "tempo_partida" in resultado["response"]
    assert "pizza" in resultado["response"]
    assert "barras" in resultado["response"]
    mock_validator.assert_called_once()
    mock_tempo.assert_called_once()

@patch("src.controller.controller_dashboard.controller_dashboard.DashboardRequestValidator")
@patch("src.controller.controller_dashboard.controller_dashboard.raise_error")
def test_controller_dashboard_erro_validacao(mock_raise, mock_validator, db_session):
    """Deve capturar erro de validação do Pydantic e chamar raise_error 400."""
    # Setup - Simula erro de validação do Pydantic
    mock_validator.side_effect = ValidationError.from_exception_data(
        title="Erro", line_errors=[]
    )

    # Execução
    controller_dashboard(tipo_filtro=None, db=db_session, id_user_request="user123")

    # Validação
    mock_raise.assert_called_once_with(
        400, "Filtros inválidos", "Verifique os parâmetros enviados"
    )

@patch("src.controller.controller_dashboard.controller_dashboard.DashboardRequestValidator")
@patch("src.controller.controller_dashboard.controller_dashboard.raise_error")
def test_controller_dashboard_erro_critico(mock_raise, mock_validator, db_session):
    """Deve capturar qualquer exceção inesperada e retornar erro 500."""
    # Setup
    mock_validator.side_effect = Exception("Erro de conexão com Redis ou DB")

    # Execução
    controller_dashboard(tipo_filtro="global", db=db_session, id_user_request="1")

    # Validação
    mock_raise.assert_called_once_with(
        500, "Erro interno", "Não foi possível gerar os dados do dashboard"
    )

def test_controller_dashboard_datas_default(db_session):
    """Valida se o controller aplica as datas default (1970 e hoje) corretamente."""
    with patch("src.controller.controller_dashboard.controller_dashboard.DashboardRequestValidator") as mock_v:
        with patch("src.controller.controller_dashboard.controller_dashboard.verificar_label_tempo"):
            # Mockamos apenas o necessário para chegar no validador
            controller_dashboard(tipo_filtro="geral", db=db_session, id_user_request="1")
            
            # Pegamos os argumentos passados para o validador no primeiro call
            args, kwargs = mock_v.call_args
            assert kwargs['data_inicio'] == "1970-01-01"
            assert len(kwargs['data_fim']) == 10 # Formato YYYY-MM-DD