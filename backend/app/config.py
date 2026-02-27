"""
Configuración de la aplicación FastAPI.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Configuración de la aplicación."""
    
    # Database
    # Desarrollo local: SQLite
    # Producción: PostgreSQL
    database_url: str = "sqlite:///./litho.db"
    
    # API
    api_title: str = "Litho - API de Cotización de Imprenta"
    api_version: str = "1.0.0"
    api_description: str = "API para cotizaciones de artes gráficas"
    
    # CORS
    cors_origins: list[str] = ["http://localhost:3000", "http://localhost:5173"]
    
    class Config:
        env_file = ".env"
        case_sensitive = False


@lru_cache()
def get_settings() -> Settings:
    """Obtiene la configuración cacheada."""
    return Settings()