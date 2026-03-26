import pytest
from unittest.mock import MagicMock, patch
from sqlalchemy.orm import Session

# Ajuste o import para o caminho real do seu arquivo
from src.controller.controller_login.login_controller import logar_usuario 

class TestLogarUsuario:

    @patch("src.controller.controller_login.login_controller.Login_validator")
    @patch("src.controller.controller_login.login_controller.login_usuario")
    def test_logar_usuario_sucesso(self, mock_login_func, mock_validator_class):
        """
        Testa se o fluxo de login valida os dados e chama o serviço de auth 
        com os parâmetros corretos.
        """
        # --- ARRANGE (Configuração) ---
        db = MagicMock(spec=Session)
        username_teste = "admin_user"
        senha_teste = "secret123"
        
        # Simulamos o comportamento do DTO/Validator
        mock_dto = MagicMock()
        mock_dto.username = username_teste
        mock_dto.senha = senha_teste
        mock_validator_class.return_value = mock_dto
        
        # Simulamos o retorno do serviço de autenticação (ex: um token ou objeto user)
        expected_return = {"access_token": "fake-token", "token_type": "bearer"}
        mock_login_func.return_value = expected_return

        # --- ACT (Execução) ---
        resultado = logar_usuario(db, username_teste, senha_teste)

        # --- ASSERT (Verificação) ---
        
        # 1. Garante que o validador foi chamado com os dados crus
        mock_validator_class.assert_called_once_with(
            username=username_teste,
            senha=senha_teste
        )

        # 2. Garante que a função de banco/auth recebeu os dados vindos DO DTO
        # (Isso prova que você não está usando as variáveis soltas, mas sim o objeto validado)
        mock_login_func.assert_called_once_with(
            db, 
            mock_dto.username, 
            mock_dto.senha
        )

        # 3. Verifica se o retorno da função é o que o serviço de auth devolveu
        assert resultado == expected_return

    @patch("src.controller.controller_login.login_controller.Login_validator")
    def test_logar_usuario_falha_validacao(self, mock_validator_class):
        """
        Testa se, caso o Login_validator lance uma exceção (ex: senha curta),
        a função interrompe a execução (comportamento padrão do Python/Pydantic).
        """
        # Arrange
        mock_validator_class.side_effect = ValueError("Dados inválidos")
        
        # Act & Assert
        with pytest.raises(ValueError, match="Dados inválidos"):
            logar_usuario(MagicMock(), "user", "123")