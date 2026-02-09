# Dushi Quote - Flujo de Desarrollo Local a Producción

## Estrategia de Desarrollo

### Fase 1: Desarrollo Local (Mac de Luis)
**Duración**: 2-3 semanas
**Objetivo**: Sistema funcional con todas las features principales

### Fase 2: Pruebas de Integración (CCX33 - Staging)
**Duración**: 3-5 días
**Objetivo**: Validar que funciona en el entorno real sin afectar producción

### Fase 3: Producción (CCX33 - Producción)
**Duración**: 1 día
**Objetivo**: Go live con monitoreo

---

## Setup del Entorno de Desarrollo Local

### 1. Estructura de Directorios
```
~/Projects/DushiQuote/
├── backend/                    # FastAPI
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── models/
│   │   ├── routers/
│   │   ├── services/
│   │   └── utils/
│   ├── migrations/
│   ├── tests/
│   ├── requirements.txt
│   ├── .env.local
│   └── alembic.ini
├── frontend/                   # React
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── hooks/
│   │   ├── services/
│   │   └── types/
│   ├── public/
│   ├── package.json
│   ├── .env.local
│   └── vite.config.ts
├── shared/                     # Configuraciones compartidas
│   ├── docker-compose.yml
│   └── nginx.conf
├── docs/                       # Documentación
└── scripts/                    # Scripts de deploy
    ├── deploy-local.sh
    ├── deploy-staging.sh
    └── deploy-production.sh
```

### 2. Instalación de Dependencias

#### Backend (FastAPI)
```bash
# Crear entorno virtual
cd ~/Projects/DushiQuote/backend
python3.11 -m venv venv
source venv/bin/activate

# Instalar dependencias
pip install -r requirements.txt

# requirements.txt
fastapi==0.104.1
uvicorn[standard]==0.24.0
sqlalchemy==2.0.23
alembic==1.12.1
psycopg2-binary==2.9.9
pydantic==2.5.0
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
weasyprint==60.2
pytest==7.4.3
pytest-asyncio==0.21.1
```

#### Frontend (React)
```bash
cd ~/Projects/DushiQuote/frontend
npm install

# package.json dependencies
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.18.0",
    "@tanstack/react-query": "^5.8.4",
    "axios": "^1.6.2",
    "formik": "^2.4.5",
    "yup": "^1.3.3",
    "@mui/material": "^5.14.18",
    "@mui/icons-material": "^5.14.18",
    "react-pdf": "^7.5.1",
    "date-fns": "^2.30.0"
  },
  "devDependencies": {
    "@types/react": "^18.2.37",
    "@types/react-dom": "^18.2.15",
    "@vitejs/plugin-react": "^4.2.0",
    "vite": "^5.0.0",
    "typescript": "^5.2.2"
  }
}
```

### 3. Base de Datos Local

#### Opción A: PostgreSQL Docker
```yaml
# ~/Projects/DushiQuote/shared/docker-compose.yml
version: '3.8'

services:
  postgres:
    image: postgres:15-alpine
    container_name: dushi-quote-db
    environment:
      POSTGRES_USER: dushi
      POSTGRES_PASSWORD: dushi123
      POSTGRES_DB: dushi_quote_dev
    ports:
      - "5432:5432"
    volumes:
      - postgres_data:/var/lib/postgresql/data
    restart: unless-stopped

  redis:
    image: redis:7-alpine
    container_name: dushi-quote-redis
    ports:
      - "6379:6379"
    restart: unless-stopped

volumes:
  postgres_data:
```

```bash
# Iniciar base de datos
cd ~/Projects/DushiQuote/shared
docker-compose up -d

# Verificar
docker ps
```

#### Opción B: PostgreSQL Local
```bash
# Instalar PostgreSQL (si no está instalado)
brew install postgresql@15
brew services start postgresql@15

# Crear base de datos
createdb dushi_quote_dev
createuser dushi --pwprompt

# Configurar permisos
psql -d dushi_quote_dev -c "GRANT ALL PRIVILEGES ON DATABASE dushi_quote_dev TO dushi;"
```

### 4. Variables de Entorno Local

#### Backend (.env.local)
```bash
# ~/Projects/DushiQuote/backend/.env.local
# Database
DATABASE_URL=postgresql://dushi:dushi123@localhost:5432/dushi_quote_dev

# API
SECRET_KEY=dev-secret-key-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=480

# CORS
CORS_ORIGINS=["http://localhost:5173", "http://127.0.0.1:5173"]

# Development
DEBUG=True
LOG_LEVEL=DEBUG

# CRM Integration (simulado en desarrollo)
CRM_API_KEY=dev-crm-key
CRM_BASE_URL=http://localhost:3001
N8N_WEBHOOK_URL=http://localhost:5678

# PDF
PDF_TEMPLATE_PATH=./templates
PDF_ASSETS_PATH=./assets
```

#### Frontend (.env.local)
```bash
# ~/Projects/DushiQuote/frontend/.env.local
VITE_API_BASE_URL=http://localhost:8000/api/v1
VITE_APP_NAME=Dushi Quote (Dev)
VITE_ENV=development
```

### 5. Scripts de Desarrollo

#### backend/start-dev.sh
```bash
#!/bin/bash
cd "$(dirname "$0")"
source venv/bin/activate
export $(cat .env.local | xargs)

# Iniciar servidor de desarrollo
uvicorn app.main:app \
  --host 0.0.0.0 \
  --port 8000 \
  --reload \
  --log-level debug
```

#### frontend/start-dev.sh
```bash
#!/bin/bash
cd "$(dirname "$0")"
export $(cat .env.local | xargs)

# Iniciar servidor de desarrollo
npm run dev
```

## Flujo de Trabajo Git

### 1. Estructura de Ramas
```
main                    # Producción (CCX33)
├── develop             # Staging/Integración (CCX33)
└── feature/*           # Features en desarrollo (Local)
```

### 2. Git Flow

```bash
# Inicializar repositorio
cd ~/Projects/DushiQuote
git init
git remote add origin git@github.com:dushi/dushi-quote.git

# Crear ramas principales
git checkout -b main
git checkout -b develop

# Trabajar en una feature
git checkout -b feature/calculo-pliegos

# Desarrollar...
git add .
git commit -m "feat: calculo de pliegos segun tamaño de maquina"

# Subir feature
git push origin feature/calculo-pliegos

# Merge a develop (después de PR/review)
git checkout develop
git merge feature/calculo-pliegos
git push origin develop

# Merge a main (después de testing en develop)
git checkout main
git merge develop
git push origin main
```

### 3. Commits Semánticos
```bash
feat: nueva funcionalidad
fix: corrección de bug
docs: documentación
style: formato, estilos
refactor: refactorización
test: tests
chore: mantenimiento
```

## Simulación de Integración en CCX33 (Staging)

### 1. Setup del Entorno de Staging

```bash
# Conectar a CCX33
ssh dushi@ccx33.dushi.com

# Crear directorio de staging
sudo mkdir -p /opt/dushi-quote-staging
sudo chown dushi:dushi /opt/dushi-quote-staging

# Clonar repositorio
cd /opt/dushi-quote-staging
git clone https://github.com/dushi/dushi-quote.git .
git checkout develop
```

### 2. Configuración de Staging

#### Backend (.env.staging)
```bash
# /opt/dushi-quote-staging/backend/.env
DATABASE_URL=postgresql://quote_user:pass@localhost:5432/quote_staging
SECRET_KEY=staging-secret-key-from-vault
CORS_ORIGINS=["https://staging-quote.dushi.com"]
CRM_BASE_URL=https://crm.dushi.com/api
N8N_WEBHOOK_URL=https://n8n.dushi.com/webhook
DEBUG=False
```

#### Frontend (.env.staging)
```bash
# /opt/dushi-quote-staging/frontend/.env
VITE_API_BASE_URL=https://staging-quote.dushi.com/api/v1
VITE_APP_NAME=Dushi Quote (Staging)
VITE_ENV=staging
```

### 3. Script de Deploy Staging
```bash
#!/bin/bash
# /opt/dushi-quote-staging/scripts/deploy-staging.sh

set -e

echo "🚀 Deploying Dushi Quote Staging..."

# Variables
APP_DIR="/opt/dushi-quote-staging"
BACKEND_DIR="$APP_DIR/backend"
FRONTEND_DIR="$APP_DIR/frontend"
USER="dushi-quote"

# Actualizar código
echo "📥 Pulling latest changes..."
cd $APP_DIR
git checkout develop
git pull origin develop

# Backend deploy
echo "🔧 Deploying backend..."
cd $BACKEND_DIR
sudo -u $USER pip install -r requirements.txt
sudo -u $USER alembic upgrade head

# Frontend deploy
echo "🎨 Deploying frontend..."
cd $FRONTEND_DIR
sudo -u $USER npm install
sudo -u $USER npm run build

# Restart services
echo "🔄 Restarting services..."
sudo systemctl restart dushi-quote-staging
sudo systemctl restart dushi-quote-staging-worker

echo "✅ Staging deploy completed!"
```

### 4. Systemd Service para Staging
```ini
# /etc/systemd/system/dushi-quote-staging.service
[Unit]
Description=Dushi Quote Staging API
After=network.target

[Service]
Type=uvicorn
User=dushi-quote
Group=dushi-quote
WorkingDirectory=/opt/dushi-quote-staging/backend
Environment="PATH=/opt/dushi-quote-staging/backend/venv/bin"
EnvironmentFile=/opt/dushi-quote-staging/backend/.env
ExecStart=/opt/dushi-quote-staging/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8001 --workers 2
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

### 5. Nginx Config para Staging
```nginx
# /etc/nginx/sites-available/staging-quote.dushi.com
server {
    listen 80;
    server_name staging-quote.dushi.com;

    # Frontend
    location / {
        root /opt/dushi-quote-staging/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # API
    location /api {
        proxy_pass http://127.0.0.1:8001;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Migración a Producción (CCX33)

### 1. Plan de Go Live

```bash
# Día 1: Preparación
ssh dushi@ccx33.dushi.com
sudo mkdir -p /opt/dushi-quote-production
sudo chown dushi:dushi /opt/dushi-quote-production

# Día 2: Deploy
./scripts/deploy-production.sh

# Día 3: Testing & Monitor
# Verificar logs, performance, integraciones
```

### 2. Script de Deploy Producción
```bash
#!/bin/bash
# /opt/dushi-quote-production/scripts/deploy-production.sh

set -e

echo "🚀 Deploying Dushi Quote Production..."

# Variables
APP_DIR="/opt/dushi-quote-production"
BACKUP_DIR="/backup/pre-deploy-$(date +%Y%m%d-%H%M%S)"
USER="dushi-quote"

# Backup antes de deploy
echo "💾 Creating backup..."
sudo mkdir -p $BACKUP_DIR
sudo cp -r $APP_DIR $BACKUP_DIR/
sudo -u postgres pg_dump quote_prod | gzip > $BACKUP_DIR/quote_db.sql.gz

# Maintenance mode (opcional)
# sudo nginx -s reload (con maintenance page)

# Actualizar código
echo "📥 Pulling latest changes..."
cd $APP_DIR
git checkout main
git pull origin main

# Backend deploy
echo "🔧 Deploying backend..."
cd $APP_DIR/backend
sudo -u $USER pip install -r requirements.txt
sudo -u $USER alembic upgrade head

# Frontend deploy
echo "🎨 Deploying frontend..."
cd $APP_DIR/frontend
sudo -u $USER npm install
sudo -u $USER npm run build

# Restart services
echo "🔄 Restarting services..."
sudo systemctl restart dushi-quote
sudo systemctl restart dushi-quote-worker

# Health check
echo "❤️  Health check..."
sleep 5
curl -f https://quote.dushi.com/api/health || exit 1

# Clear cache (si aplica)
# redis-cli FLUSHALL

echo "✅ Production deploy completed!"
```

### 3. Checklist de Go Live

- [ ] Backup completo del servidor
- [ ] DNS configurado (quote.dushi.com)
- [ ] SSL certificates (Let's Encrypt)
- [ ] Variables de entorno configuradas
- [ ] Base de datos migrada
- [ ] Services configurados (systemd)
- [ ] Nginx configurado
- [ ] Firewall actualizado
- [ ] Monitoreo activo
- [ ] Backup automation
- [ ] Rollback plan documentado

### 4. Rollback Plan
```bash
#!/bin/bash
# /opt/dushi-quote-production/scripts/rollback.sh

set -e

echo "🔄 Rolling back to previous version..."

# Variables
BACKUP_DIR="/backup/pre-deploy-20240208-143000"  # Último backup
APP_DIR="/opt/dushi-quote-production"

# Detener servicios
sudo systemctl stop dushi-quote
sudo systemctl stop dushi-quote-worker

# Restaurar archivos
sudo rm -rf $APP_DIR
sudo cp -r $BACKUP_DIR/dushi-quote-production $APP_DIR

# Restaurar base de datos
sudo -u postgres dropdb quote_prod
sudo -u postgres createdb quote_prod
zcat $BACKUP_DIR/quote_db.sql.gz | sudo -u postgres psql quote_prod

# Reiniciar servicios
sudo systemctl start dushi-quote
sudo systemctl start dushi-quote-worker

echo "✅ Rollback completed!"
```

## Flujo Completo: Local → Staging → Producción

```mermaid
flowchart LR
    subgraph "Fase 1: Desarrollo Local"
        A[Mac Local] --> B[Git Commit]
        B --> C[Git Push]
    end
    
    subgraph "Fase 2: Integración"
        C --> D[Git Pull en CCX33]
        D --> E[Deploy Staging]
        E --> F[Test en staging-quote.dushi.com]
        F --> G{¿Aprobado?}
        G -->|No| A
        G -->|Sí| H[Merge a main]
    end
    
    subgraph "Fase 3: Producción"
        H --> I[Git Pull producción]
        I --> J[Deploy Producción]
        J --> K[Go Live quote.dushi.com]
        K --> L[Monitor]
    end
```

## Comandos Diarios de Desarrollo

### Iniciar desarrollo local
```bash
cd ~/Projects/DushiQuote

# Terminal 1: Backend
./backend/start-dev.sh

# Terminal 2: Frontend
./frontend/start-dev.sh

# Terminal 3: Git
# Trabajar en features...
```

### Subir cambios
```bash
git add .
git commit -m "feat: calculo de costos de papel"
git push origin feature/calculo-papel

# Crear Pull Request a develop
```

### Deploy a staging
```bash
# Conectar a CCX33
ssh dushi@ccx33.dushi.com

# Deploy staging
cd /opt/dushi-quote-staging
./scripts/deploy-staging.sh
```

### Deploy a producción
```bash
# Después de aprobar staging
cd /opt/dushi-quote-production
./scripts/deploy-production.sh
```

## Mejores Prácticas

### 1. Commits Atómicos
```bash
# ✅ Bien
git commit -m "feat: calculo de pliegos para SpeedMaster"

# ❌ Mal
git commit -m "varios cambios"
```

### 2. Testing Antes de Push
```bash
# Backend tests
pytest

# Frontend tests
npm test

# Linting
black .
flake8
```

### 3. Documentación
```bash
# Actualizar docs si cambia API
git commit -m "docs: actualizar endpoint de cotizaciones"
```

### 4. Versiones
```bash
# Tag de versión en producción
git tag -a v1.0.0 -m "Primera versión en producción"
git push origin v1.0.0
```

---

## Timeline Estimado

**Semana 1-2**: Desarrollo local core features
**Semana 3**: Testing local y ajustes
**Día 1**: Setup staging en CCX33
**Día 2-4**: Testing integración
**Día 5**: Go live producción

**Total**: 3 semanas aproximadamente

---

**¿Listo para empezar con el desarrollo local?** Puedo crear los archivos iniciales del proyecto (package.json, requirements.txt, etc.) para que solo necesites ejecutar comandos.