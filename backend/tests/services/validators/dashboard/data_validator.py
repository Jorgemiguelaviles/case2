import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session
from fastapi import HTTPException
from services.requests_service.requests_auth.cadastro_service import post_cadastrar_usuario

@pytest.fixture
def db_session():
    return MagicMock(spec=Session)

@pytest.fixture
def mock_dto():
    dto = MagicMock()
    dto.username = "jorge_tech"
    dto.email = "jorge@itau.com.br"
    dto.senha = "senha123"
    return dto

@patch("services.requests_service.requests_auth.cadastro_service.hash_senha")
@patch("services.requests_service.requests_auth.cadastro_service.create_access_token")
@patch("services.requests_service.requests_auth.cadastro_service.uuid.uuid4")
def test_cadastro_usuario_sucesso(mock_uuid, mock_token, mock_hash, db_session, mock_dto):
    """Deve cadastrar um usuário com sucesso e retornar o token."""
    # Setup
    mock_hash.return_value = "hash_seguro_abc"
    mock_token.return_value = "jwt_token_gerado"
    
    # Simula que nenhum usuário foi encontrado no banco (lista vazia/None)
    db_session.query.return_value.filter.return_value.first.return_value = None
    
    # Execução
    resultado = post_cadastrar_usuario(db_session, mock_dto, "caminho/avatar.png")
    
    # Validações
    assert resultado["message"] == "Usuário cadastrado com sucesso"
    assert resultado["token"] == "jwt_token_gerado"
    assert db_session.add.called
    assert db_session.commit.called
    assert db_session.refresh.called

def test_cadastro_usuario_duplicado(db_session, mock_dto):
    """Deve levantar HTTPException 409 se o usuário já existir."""
    # Simula que o banco encontrou um usuário existente
    db_session.query.return_value.filter.return_value.first.return_value = MagicMock()
    
    with pytest.raises(HTTPException) as exc:
        post_cadastrar_usuario(db_session, mock_dto, "caminho/avatar.png")
    
    assert exc.value.status_code == 409
    assert exc.value.detail == "Usuário já cadastrado"

@patch("services.requests_service.requests_auth.cadastro_service.pwd_context.hash")
def test_hash_senha_funcionamento(mock_bcrypt_hash):
    """Valida se a função de hash está chamando o CryptContext corretamente."""
    from services.requests_service.requests_auth.cadastro_service import hash_senha
    
    hash_senha("minha_senha")
    mock_bcrypt_hash.assert_called_once_with("minha_senha")