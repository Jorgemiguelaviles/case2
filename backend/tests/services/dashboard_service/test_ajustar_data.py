import pytest
from datetime import datetime
from unittest.mock import MagicMock
from src.services.dashboard_service.ajustar_data import ajustar_datas

def test_ajustar_datas_preenche_defaults():
    """Deve aplicar 1970 e a data de hoje quando o DTO vier vazio."""
    # Criamos um mock do DTO com valores None
    dto_mock = MagicMock()
    dto_mock.data_inicio = None
    dto_mock.data_fim = None
    
    resultado = ajustar_datas(dto_mock)
    
    # Valida o Easter Egg de 1970
    assert resultado.data_inicio == "1970-01-01"
    
    # Valida se a data fim é a de hoje (formato YYYY-MM-DD)
    hoje_esperado = datetime.now().strftime("%Y-%m-%d")
    assert resultado.data_fim == hoje_esperado

def test_ajustar_datas_mantem_valores_existentes():
    """Não deve sobrescrever as datas se o usuário já as informou."""
    dto_mock = MagicMock()
    dto_mock.data_inicio = "2026-01-01"
    dto_mock.data_fim = "2026-02-01"
    
    resultado = ajustar_datas(dto_mock)
    
    assert resultado.data_inicio == "2026-01-01"
    assert resultado.data_fim == "2026-02-01"

def test_ajustar_datas_apenas_inicio_informado():
    """Deve manter a data_inicio informada e gerar apenas a data_fim (hoje)."""
    dto_mock = MagicMock()
    dto_mock.data_inicio = "2025-12-25"
    dto_mock.data_fim = None
    
    resultado = ajustar_datas(dto_mock)
    
    assert resultado.data_inicio == "2025-12-25"
    assert resultado.data_fim == datetime.now().strftime("%Y-%m-%d")