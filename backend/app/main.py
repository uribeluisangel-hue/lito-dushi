"""
Aplicación principal FastAPI - Litho
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .config import get_settings
from .routes import api_router
from .schemas import HealthResponse

settings = get_settings()

# Crear aplicación FastAPI
app = FastAPI(
    title=settings.api_title,
    version=settings.api_version,
    description=settings.api_description,
)

# Configurar CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Incluir rutas
app.include_router(api_router)


@app.get("/", response_model=HealthResponse)
def root():
    """Health check raíz."""
    return HealthResponse(status="ok", version=settings.api_version)


@app.get("/health", response_model=HealthResponse)
def health():
    """Health check."""
    return HealthResponse(status="ok", version=settings.api_version)


# Evento de inicio
@app.on_event("startup")
async def startup_event():
    print(f"🚀 Litho API iniciando...")
    print(f"   Título: {settings.api_title}")
    print(f"   Versión: {settings.api_version}")
    print(f"   Base de datos: {settings.database_url.split('@')[1] if '@' in settings.database_url else 'localhost'}")


# Evento de cierre
@app.on_event("shutdown")
async def shutdown_event():
    print("👋 Litho API cerrando...")