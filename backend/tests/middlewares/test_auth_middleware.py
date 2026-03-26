import os
import pytest
import jwt

from fastapi import FastAPI
from fastapi.testclient import TestClient

from your_middleware_file import AuthMiddleware  # substitua pelo nome do arquivo

# Configuração para teste
SECRET_KEY = "test_secret"
ALGORITHM = "HS256"
os.environ["SECRET_KEY"] = SECRET_KEY

# Cria app de teste
app = FastAPI()
app.add_middleware(AuthMiddleware)

# Rota de teste
@app.get("/protegido")
async def protegido():
    return {"msg": "Acesso permitido"}

client = TestClient(app)

# --- Helpers para gerar tokens ---
def gerar_token_valido(expiracao_segundos: int = 60):
    payload = {"sub": "teste"}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

def gerar_token_expirado():
    import datetime
    payload = {"sub": "teste", "exp": datetime.datetime.utcnow() - datetime.timedelta(seconds=1)}
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

# --- Testes ---
def test_acesso_sem_token():
    response = client.get("/protegido")
    assert response.status_code == 401
    assert response.json()["detail"] == "Acesso negado. Faça login."
    assert response.headers["Access-Control-Allow-Origin"] == "http://localhost:4200"

def test_acesso_com_token_invalido():
    headers = {"Authorization": "Bearer token_invalido"}
    response = client.get("/protegido", headers=headers)
    assert response.status_code == 401
    assert response.json()["detail"] == "Token inválido."

def test_acesso_com_token_expirado():
    token = gerar_token_expirado()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/protegido", headers=headers)
    assert response.status_code == 401
    assert response.json()["detail"] == "Sessão expirada."

def test_acesso_com_token_valido():
    token = gerar_token_valido()
    headers = {"Authorization": f"Bearer {token}"}
    response = client.get("/protegido", headers=headers)
    assert response.status_code == 200
    assert response.json()["msg"] == "Acesso permitido"

def test_rota_whitelist_sem_token():
    response = client.get("/docs")
    assert response.status_code == 200