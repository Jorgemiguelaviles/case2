from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# 🛡️ Rate limit
from slowapi.errors import RateLimitExceeded
from helper.security_config import limiter

# 🔗 Routers
from routers.login import logins_routers
from routers.dashboard import dashboard_routers
from routers.game import game_routers

# 🔐 Middleware
from middlewares.AuthMiddleware import AuthMiddleware


# ==============================
# 🚀 CONFIGURAÇÃO DO FASTAPI
# ==============================
app = FastAPI(
    title="🧠 Mastermind API",
    description="""
## 🎮 Sistema Mastermind (Senha)

API desenvolvida como **case técnico Itaú Unibanco**, simulando um jogo estilo Mastermind com:

- 🔐 Autenticação segura com rate limit
- 🎮 Lógica completa de jogo
- 📊 Dashboard com ranking e estatísticas
- 🧠 Sistema de tentativas e validação de jogadas

---

## 🧬 Arquitetura

A API segue uma estrutura modular:

- `routers/` → Endpoints organizados por domínio
- `controllers/` → Regras de negócio
- `schemas/` → Validação e resposta (Pydantic)
- `middlewares/` → Segurança e autenticação
- `models/` → Persistência (SQLAlchemy)

---

## ⚡ Segurança

- Rate limiting contra brute force
- Middleware de autenticação
- Validação de entrada com schemas
""",
    version="1.0.0",
    contact={
        "name": "Jorge Miguel",
        "url": "https://github.com/seu-usuario",
    },
    docs_url="/docs",
    redoc_url="/redoc",

    # 🔥 Organização visual do Swagger
    openapi_tags=[
        {
            "name": "Autenticação",
            "description": "Login, cadastro e segurança de acesso 🔐"
        },
        {
            "name": "Jogo",
            "description": "Endpoints principais do Mastermind 🎮"
        },
        {
            "name": "Dashboard",
            "description": "Ranking, estatísticas e performance 📊"
        }
    ]
)

# ==============================
# 🛡️ RATE LIMITER
# ==============================
app.state.limiter = limiter

@app.exception_handler(RateLimitExceeded)
async def rate_limit_handler(request: Request, exc: RateLimitExceeded):
    return JSONResponse(
        status_code=429,
        content={
            "detail": "🚨 Muitas tentativas detectadas. Aguarde alguns minutos e tente novamente."
        }
    )

# ==============================
# 🌐 MIDDLEWARES
# ==============================
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(AuthMiddleware)

# ==============================
# 🔗 ROTAS
# ==============================
app.include_router(
    logins_routers,
    tags=["Autenticação"]
)

app.include_router(
    game_routers,
    tags=["Jogo"]
)

app.include_router(
    dashboard_routers,
    tags=["Dashboard"]
)

# ==============================
# 🧪 HEALTH CHECK
# ==============================
@app.get("/", include_in_schema=False)
def root():
    return {
        "status": "online",
        "message": "🧠 Mastermind API rodando perfeitamente"
    }