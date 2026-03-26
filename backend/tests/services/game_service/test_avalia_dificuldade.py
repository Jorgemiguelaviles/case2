import pytest
from services.game_service.configuracao_jogo import avalia_dificuldade_quantidades

def test_avalia_dificuldade_facil():
    """Deve retornar 5 cores e 3 espaços para o modo fácil."""
    resultado = avalia_dificuldade_quantidades('facil')
    assert resultado['n_de_cores'] == 5
    assert resultado['n_de_espacos'] == 3

def test_avalia_dificuldade_medio():
    """Deve retornar 6 cores e 4 espaços para o modo médio."""
    resultado = avalia_dificuldade_quantidades('medio')
    assert resultado['n_de_cores'] == 6
    assert resultado['n_de_espacos'] == 4

def test_avalia_dificuldade_dificil():
    """Deve retornar 7 cores e 4 espaços para o modo difícil."""
    resultado = avalia_dificuldade_quantidades('dificil')
    assert resultado['n_de_cores'] == 7
    assert resultado['n_de_espacos'] == 4

def test_avalia_dificuldade_insano():
    """Deve retornar 7 cores e 5 espaços para o modo insano."""
    resultado = avalia_dificuldade_quantidades('insano')
    assert resultado['n_de_cores'] == 7
    assert resultado['n_de_espacos'] == 5

def test_avalia_dificuldade_invalida():
    """Deve garantir que o retorno seja None (ou você pode ajustar para um default) caso a string seja inválida."""
    # Como sua função não tem um 'else', ela retorna None por padrão no Python
    resultado = avalia_dificuldade_quantidades('expert')
    assert resultado is None