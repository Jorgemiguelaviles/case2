import pytest
import jwt
from datetime import datetime, timezone, timedelta
from unittest.mock import patch
from src.helper.validar_token import create_access_token, SECRET_KEY, ALGORITHM

def test_create_access_token_conteudo():
    """Deve gerar um token válido contendo os dados do usuário."""
    data = {"sub": "jorge_tech", "role": "admin"}
    
    token = create_access_token(data)
    
    # Decodifica o token para validar o conteúdo
    decoded_data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    
    assert decoded_data["sub"] == "jorge_tech"
    assert decoded_data["role"] == "admin"
    assert "exp" in decoded_data

def test_create_access_token_expiracao():
    """Deve garantir que o tempo de expiração está sendo calculado corretamente."""
    data = {"user_id": 1}
    
    # Vamos mockar o datetime para garantir precisão no teste de expiração
    fixed_now = datetime.now(timezone.utc)
    with patch("services.auth_service.datetime") as mock_datetime:
        mock_datetime.now.return_value = fixed_now
        
        token = create_access_token(data)
        decoded_data = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        
        # O exp deve ser exatamente 60 minutos após o "now" mockado
        expected_exp = int((fixed_now + timedelta(minutes=60)).timestamp())
        
        # O JWT armazena timestamps inteiros, então comparamos a margem de 1s
        assert abs(decoded_data["exp"] - expected_exp) <= 1

def test_token_invalido_com_chave_errada():
    """Deve falhar ao tentar decodificar o token com uma chave secreta diferente."""
    token = create_access_token({"test": "data"})
    
    with pytest.raises(jwt.exceptions.InvalidSignatureError):
        jwt.decode(token, "CHAVE_ERRADA_123", algorithms=[ALGORITHM])