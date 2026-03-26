import pytest
from fastapi.testclient import TestClient
from unittest.mock import MagicMock, patch
from io import BytesIO

# Ajuste para o local onde seu 'app' ou 'logins_routers' é importado
from src.main import app 
from src.helper.helper_db import get_db

client = TestClient(app)

class TestLoginRouters:

    @pytest.fixture
    def mock_db(self):
        return MagicMock()

    @patch("src.controller.controller_login.login_controller.logar_usuario")
    def test_logar_sucesso(self, mock_logar, mock_db):
        """Testa login enviando JSON (BaseModel)."""
        # Configura o mock
        mock_logar.return_value = {"status": "success", "user_id": "123"}
        
        # Override do banco
        app.dependency_overrides[get_db] = lambda: mock_db
        
        payload = {
            "username": "jorge_itau",
            "senha": "password123"
        }
        
        # Nota: Aqui usamos json= porque a rota espera o LoginRequest (Pydantic)
        response = client.post("/login", json=payload)
        
        assert response.status_code == 200
        assert response.json()["response"]["status"] == "success"
        
        mock_logar.assert_called_once_with(mock_db, "jorge_itau", "password123")
        app.dependency_overrides.clear()

    @patch("src.controller.controller_login.create_acesso_controller.cadastrar_usuario")
    def test_cadastrar_sucesso(self, mock_cadastrar, mock_db):
        """Testa cadastro enviando Form Data e arquivo (UploadFile)."""
        mock_cadastrar.return_value = {"message": "Usuário criado"}
        app.dependency_overrides[get_db] = lambda: mock_db
        
        # Dados do formulário
        data = {
            "username": "novo_usuario",
            "email": "teste@itau.com.br",
            "senha": "segredo_bancario"
        }
        
        # Simula um arquivo de imagem (avatar)
        avatar_file = ("avatar.png", BytesIO(b"conteudo_da_imagem"), "image/png")
        
        # Nota: Usamos data= para campos simples e files= para o UploadFile
        response = client.post(
            "/cadastrar",
            data=data,
            files={"avatar": avatar_file}
        )
        
        assert response.status_code == 200
        assert response.json()["response"]["message"] == "Usuário criado"
        
        # Verifica se o service foi chamado corretamente
        # (O avatar no mock será um objeto UploadFile do FastAPI)
        args, _ = mock_cadastrar.call_args
        assert args[1] == "novo_usuario"
        assert args[2] == "teste@itau.com.br"
        
        app.dependency_overrides.clear()

    def test_login_senha_faltando(self):
        """Garante que o Pydantic valide se faltar campos no JSON."""
        response = client.post("/login", json={"username": "so_o_nome"})
        assert response.status_code == 422 # Unprocessable Entity