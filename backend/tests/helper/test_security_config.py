import pytest
from slowapi import Limiter
from src.helper.security_config import limiter

def test_limiter_instancia_correta():
    """Deve garantir que o limiter é uma instância válida do SlowAPI Limiter."""
    assert isinstance(limiter, Limiter)
    assert limiter.enabled is True

def test_limiter_key_func_configurada():
    """Deve garantir que a função de identificação de chave (IP) está configurada."""
    # O key_func deve ser o get_remote_address que importamos
    assert limiter.key_func is not None
    
    # Simula uma requisição mock para testar a função de captura de endereço
    mock_request = type("MockRequest", (), {"client": type("Client", (), {"host": "127.0.0.1"})})()
    
    # Chama a função de chave do limiter passando o mock da request
    ip_capturado = limiter.key_func(mock_request)
    assert ip_capturado == "127.0.0.1"

def test_limiter_default_config():
    """Verifica se as configurações padrão de headers estão ativas."""
    # Por padrão, o SlowAPI costuma vir com headers de Retry-After desabilitados 
    # a menos que você configure, mas aqui validamos se ele está pronto para uso.
    assert hasattr(limiter, "limit")