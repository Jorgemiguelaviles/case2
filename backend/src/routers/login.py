from fastapi import APIRouter, Form, File, Request, UploadFile, Depends, status
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field

from helper.helper_db import get_db
from controller.controller_login.login_controller import logar_usuario
from controller.controller_login.create_acesso_controller import cadastrar_usuario
from helper.security_config import limiter

from interfaces.auth.login_schema import LoginResponse
from interfaces.auth.cadastro_schema import CadastroResponse
from interfaces.game.error_schema import ErrorResponse

logins_routers = APIRouter()

# ==============================
# 📥 LOGIN (JSON)
# ==============================
class LoginRequest(BaseModel):
    username: str = Field(..., example="jorge")
    senha: str = Field(..., example="Senha@123")


@logins_routers.post(
    "/login",
    response_model=LoginResponse,
    status_code=status.HTTP_200_OK,
    summary="🔐 Autenticar usuário",
    description="Realiza autenticação com validação e proteção contra brute force.",
    responses={
        400: {"model": ErrorResponse, "description": "Dados inválidos"},
        401: {"model": ErrorResponse, "description": "Usuário ou senha incorretos"},
        500: {"model": ErrorResponse, "description": "Erro interno do servidor"}
    }
)
@limiter.limit("5/10 minutes")
def login(
    request: Request,
    data: LoginRequest,
    db: Session = Depends(get_db)
    
):
    resultado = logar_usuario(db, data.username, data.senha)
    return {"response": resultado}


# ==============================
# 📥 CADASTRO (FORMDATA)
# ==============================
@logins_routers.post(
    "/cadastrar",
    response_model=CadastroResponse,
    status_code=status.HTTP_201_CREATED,
    summary="📝 Cadastrar usuário",
    description="Cria um novo usuário com validação e upload opcional de avatar.",
    responses={
        400: {"model": ErrorResponse, "description": "Erro nos dados enviados"},
        409: {"model": ErrorResponse, "description": "Usuário ou email já existe"},
        500: {"model": ErrorResponse, "description": "Erro interno do servidor"}
    }
)
def cadastrar(
    username: str = Form(..., example="jorge"),
    email: str = Form(..., example="jorge@email.com"),
    senha: str = Form(..., example="Senha@123"),
    avatar: UploadFile | None = File(None),
    db: Session = Depends(get_db)
):
    return {
        "response": cadastrar_usuario(db, username, email, senha, avatar)
    }