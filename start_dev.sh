#!/bin/bash
# Script para iniciar el entorno de desarrollo de Litho

echo "🚀 Iniciando Litho - Entorno de Desarrollo"

# Directorio del proyecto
cd "$(dirname "$0")"

# Verificar si Docker está disponible
if command -v docker &> /dev/null; then
    echo "🐳 Docker encontrado, iniciando servicios..."
    docker-compose up -d
    echo "✅ Servicios iniciados"
    echo "   - API: http://localhost:8000/docs"
    echo "   - Frontend: http://localhost:3000"
else
    echo "⚠️ Docker no disponible"
    echo ""
    echo "Para ejecutar sin Docker:"
    echo "1. Backend:"
    echo "   cd backend"
    echo "   source venv/bin/activate"
    echo "   python init_db.py  # Solo primera vez"
    echo "   uvicorn app.main:app --host 0.0.0.0 --port 8000"
    echo ""
    echo "2. Frontend:"
    echo "   cd frontend"
    echo "   npm run dev"
fi
