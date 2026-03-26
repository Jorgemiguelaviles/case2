import os

import jwt
from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

# Mesmas chaves que você usa para gerar o token
SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = "HS256"

from fastapi.responses import JSONResponse
from fastapi import Request

# ... (seu código anterior)

class AuthMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        # 1. Liberar OPTIONS (Já fizemos)
        if request.method == "OPTIONS":
            return await call_next(request)

        # 2. Whitelist (Já fizemos)
        path_whitelist = ["/login", "/cadastrar", "/docs", "/openapi.json", "/"]
        if request.url.path in path_whitelist:
            return await call_next(request)

        # FUNÇÃO AUXILIAR PARA CRIAR RESPOSTA COM CORS
        def response_com_cors(status_code: int, content: dict):
            response = JSONResponse(status_code=status_code, content=content)
            # Esses headers dizem ao Angular: "Pode ler esse erro 401!"
            response.headers["Access-Control-Allow-Origin"] = "http://localhost:4200"
            response.headers["Access-Control-Allow-Credentials"] = "true"
            return response

        # 3. Validação do Header
        auth_header = request.headers.get("Authorization")
        if not auth_header or not auth_header.startswith("Bearer "):
            return response_com_cors(401, {"detail": "Acesso negado. Faça login."})

        token = auth_header.split(" ")[1]

        try:
            jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
            return await call_next(request)
        except jwt.ExpiredSignatureError:
            return response_com_cors(401, {"detail": "Sessão expirada."})
        except jwt.InvalidTokenError:
            return response_com_cors(401, {"detail": "Token inválido."})