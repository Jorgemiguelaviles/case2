import pytest
from datetime import datetime, timedelta
from src.services.dashboard_service.verificar_label_tempo import verificar_label_tempo

def test_verificar_label_tempo_curto_periodo():
    """Deve retornar labels de dias (DD/MM) para períodos de até 30 dias."""
    data_ini = "2026-03-01"
    data_fim = "2026-03-05"
    
    resultado = verificar_label_tempo(data_ini, data_fim)
    
    # 1 a 5 de março = 5 labels
    assert len(resultado) == 5
    assert resultado[0] == "01/03"
    assert resultado[-1] == "05/03"

def test_verificar_label_tempo_longo_periodo():
    """Deve retornar labels de meses (Mes/YY) para períodos maiores que 30 dias."""
    data_ini = "2026-01-01"
    data_fim = "2026-04-10" # Jan, Fev, Mar, Abr
    
    resultado = verificar_label_tempo(data_ini, data_fim)
    
    # Esperamos 4 meses: Jan/26, Feb/26, Mar/26, Apr/26
    assert len(resultado) == 4
    assert "Jan/26" in resultado
    assert "Apr/26" in resultado

def test_verificar_label_tempo_ano_novo():
    """Garante que a transição de ano no formato Jan/27 funcione."""
    data_ini = "2025-12-01"
    data_fim = "2026-01-01"
    
    resultado = verificar_label_tempo(data_ini, data_fim)
    
    # Mais de 30 dias (31 dias), cai no caso de meses
    assert "Dec/25" in resultado
    assert "Jan/26" in resultado

def test_verificar_label_tempo_erro_formato():
    """Deve retornar 7 dias (hoje - 6) caso o formato da data seja inválido."""
    # Enviando strings que não são datas
    resultado = verificar_label_tempo("data-errada", "outra-errada")
    
    # O fallback gera 7 labels (diferenca_dias=6 + 1)
    assert len(resultado) == 7
    # O último label deve ser o dia de hoje
    hoje_formatado = datetime.now().strftime("%d/%m")
    assert resultado[-1] == hoje_formatado

def test_verificar_label_tempo_mesmo_dia():
    """Deve retornar 1 label se data_inicio e data_fim forem iguais."""
    data = "2026-03-25"
    resultado = verificar_label_tempo(data, data)
    
    assert len(resultado) == 1
    assert resultado[0] == "25/03"