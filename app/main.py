from fastapi import FastAPI
from .database import Base, engine
from .routes import users, profile, generate

app = FastAPI(title="Gerador de Curriculo Online")

# Cria as tabelas do banco (se ainda não existirem)
Base.metadata.create_all(bind=engine)

# Inclui rotas
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(profile.router, prefix="/profile", tags=["profile"])
app.include_router(generate.router, prefix="/generate", tags=["generate"])
