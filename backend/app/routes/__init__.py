"""
Rutas de la API.
"""

from fastapi import APIRouter

from .quotes import router as quotes_router
from .papers import router as papers_router
from .presses import router as presses_router
from .products import router as products_router
from .laminates import router as laminates_router
from .clients import router as clients_router

# Router principal que combina todas las rutas
api_router = APIRouter()

# Incluir todas las rutas
api_router.include_router(quotes_router)
api_router.include_router(papers_router)
api_router.include_router(presses_router)
api_router.include_router(products_router)
api_router.include_router(laminates_router)
api_router.include_router(clients_router)