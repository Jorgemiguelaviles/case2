import pytest
from unittest.mock import MagicMock, patch
from fastapi import UploadFile
from sqlalchemy.orm import Session

# Substitua 'seu_projeto' pelo nome do diretório raiz onde o código reside
from src.controller.controller_login.create_acesso_controller import cadastrar_usuario 

class TestCadastrarUsuario:

    @patch("src.controller.controller_login.create_acesso_controller.Login_create_validator")
    @patch("src.controller.controller_login.create_acesso_controller.validar_avatar")
    @patch("src.controller.controller_login.create_acesso_controller.salvar_avatar")
    @patch("src.controller.controller_login.create_acesso_controller.post_cadastrar_usuario")
    def test_cadastrar_usuario_com_avatar_sucesso(
        self, 
        mock_post, 
        mock_salvar, 
        mock_validar, 
        mock_dto_class
    ):
        """Testa o fluxo completo de cadastro quando um avatar é fornecido."""
        # Configuração (Arrange)
        db = MagicMock(spec=Session)
        mock_avatar = MagicMock(spec=UploadFile)
        mock_dto_instance = MagicMock()
        mock_dto_class.return_value = mock_dto_instance
        mock_salvar.return_value = "caminho/do/avatar.png"
        mock_post.return_value = {"id": 1, "status": "criado"}

        # Execução (Act)
        resultado = cadastrar_usuario(
            db=db, 
            username="testuser", 
            email="test@email.com", 
            senha="password123", 
            avatar=mock_avatar
        )

        # Asserções (Assert)
        # 1. Verifica se o DTO foi instanciado com os dados corretos
        mock_dto_class.assert_called_once_with(
            username="testuser", 
            email="test@email.com", 
            senha="password123"
        )
        
        # 2. Verifica se as funções de avatar foram chamadas
        mock_validar.assert_called_once_with(mock_avatar)
        mock_salvar.assert_called_once_with(mock_avatar)
        
        # 3. Verifica a chamada final ao serviço de persistência
        mock_post.assert_called_once_with(db, mock_dto_instance, "caminho/do/avatar.png")
        assert resultado == {"id": 1, "status": "criado"}

    @patch("src.controller.controller_login.create_acesso_controller.Login_create_validator")
    @patch("src.controller.controller_login.create_acesso_controller.post_cadastrar_usuario")
    def test_cadastrar_usuario_sem_avatar_sucesso(
        self, 
        mock_post, 
        mock_dto_class
    ):
        """Testa o cadastro quando o campo avatar é None."""
        # Configuração (Arrange)
        db = MagicMock(spec=Session)
        mock_dto_instance = MagicMock()
        mock_dto_class.return_value = mock_dto_instance
        mock_post.return_value = {"id": 2, "status": "criado"}

        # Execução (Act)
        resultado = cadastrar_usuario(
            db=db, 
            username="noavatar", 
            email="no@avatar.com", 
            senha="password123", 
            avatar=None
        )

        # Asserções (Assert)
        # O post_cadastrar_usuario deve receber None no lugar do nome do avatar
        mock_post.assert_called_once_with(db, mock_dto_instance, None)
        assert resultado == {"id": 2, "status": "criado"}