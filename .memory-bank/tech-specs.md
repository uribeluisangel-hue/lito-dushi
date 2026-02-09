# Dushi Quote - Especificaciones Técnicas

## 1. Stack Tecnológico

### Backend - FastAPI
```yaml
Framework: FastAPI 0.104.0+
Python: 3.11+
Dependencias principales:
  - fastapi: Framework web moderno
  - uvicorn: ASGI server
  - sqlalchemy: ORM
  - alembic: Migraciones de base de datos
  - pydantic: Validación de datos
  - python-jose: JWT authentication
  - passlib: Password hashing
  - python-multipart: Form data parsing
  - weasyprint: PDF generation
  - psycopg2: PostgreSQL driver
```

### Frontend - React
```yaml
Framework: React 18.2.0+
Build Tool: Vite 4.0+
Dependencias principales:
  - react: UI library
  - react-router-dom: Routing
  - @tanstack/react-query: Data fetching
  - axios: HTTP client
  - formik: Form management
  - yup: Form validation
  - material-ui: Component library
  - react-pdf: PDF preview
  - date-fns: Date utilities
```

### Base de Datos - PostgreSQL
```yaml
Version: PostgreSQL 15+
Extensions:
  - postgis: Geospatial data (si se requiere)
  - pgcrypto: Cryptographic functions
  - uuid-ossp: UUID generation
```

### Infraestructura
```yaml
Producción:
  - VPS: Hetzner CX22 (2 vCPU, 4GB RAM, 40GB SSD)
  - OS: Ubuntu 22.04 LTS
  - Proxy: Nginx 1.24+
  - Process Manager: systemd
  
Desarrollo:
  - OS: macOS (M1/M2)
  - Local DB: PostgreSQL 15 (Docker)
  - Node: 20.x
  - Python: 3.11.x
```

## 2. Requisitos del Sistema

### Requisitos Mínimos (Producción)
- **CPU**: 2 cores (x86_64 o ARM64)
- **RAM**: 4GB (8GB recomendado)
- **Storage**: 40GB SSD (100GB recomendado)
- **Network**: 1 Gbps conexión
- **OS**: Ubuntu 22.04 LTS o compatible

### Requisitos de Desarrollo
- **Python**: 3.11+
- **Node.js**: 20.x
- **PostgreSQL**: 15+
- **Git**: 2.30+
- **Docker**: 24+ (opcional)

### Requisitos de Red
- Puerto 80 (HTTP)
- Puerto 443 (HTTPS)
- Puerto 8000 (API - interno)
- Puerto 3000 (Dev server - opcional)

## 3. Configuración de Base de Datos

### Estructura de Tablas

#### Tabla: customers
```sql
CREATE TABLE customers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    phone VARCHAR(50),
    rfc VARCHAR(13),
    crm_id VARCHAR(100),
    address TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

CREATE INDEX idx_customers_email ON customers(email);
CREATE INDEX idx_customers_crm_id ON customers(crm_id);
```

#### Tabla: quotes
```sql
CREATE TABLE quotes (
    id SERIAL PRIMARY KEY,
    customer_id INTEGER REFERENCES customers(id),
    machine_id INTEGER REFERENCES machines(id),
    status VARCHAR(50) DEFAULT 'draft',
    title VARCHAR(255),
    quantity INTEGER NOT NULL,
    pages INTEGER NOT NULL,
    final_width DECIMAL(6,2) NOT NULL,
    final_height DECIMAL(6,2) NOT NULL,
    colors VARCHAR(20),
    delivery_date DATE,
    notes TEXT,
    total_cost DECIMAL(12,2),
    calculated_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_quotes_customer ON quotes(customer_id);
CREATE INDEX idx_quotes_status ON quotes(status);
CREATE INDEX idx_quotes_created ON quotes(created_at);
```

#### Tabla: machines
```sql
CREATE TABLE machines (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    model VARCHAR(100),
    max_width DECIMAL(6,2),
    max_height DECIMAL(6,2),
    usable_width DECIMAL(6,2) NOT NULL,
    usable_height DECIMAL(6,2) NOT NULL,
    speed_per_hour INTEGER,
    setup_time INTEGER,
    hourly_rate DECIMAL(10,2),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Tabla: papers
```sql
CREATE TABLE papers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100),
    grammage INTEGER,
    width DECIMAL(6,2) NOT NULL,
    height DECIMAL(6,2) NOT NULL,
    cost_per_kg DECIMAL(10,4),
    cost_per_ream DECIMAL(10,4),
    supplier VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX idx_papers_type ON papers(type);
```

### Migraciones con Alembic
```bash
# Inicializar migraciones
alembic init migrations

# Crear nueva migración
alembic revision --autogenerate -m "descripcion"

# Aplicar migraciones
alembic upgrade head

# Revertir migración
alembic downgrade -1
```

## 4. Especificaciones de API

### Autenticación
```yaml
Método: JWT (JSON Web Tokens)
Endpoints protegidos: Todos excepto /docs, /health

Headers:
  Authorization: Bearer <token>
  Content-Type: application/json

Token payload:
  {
    "sub": "user_id",
    "exp": 1234567890,
    "iat": 1234567890,
    "scope": ["read", "write"]
  }
```

### Rate Limiting
```yaml
General: 100 requests por minuto
Cotizaciones: 50 requests por minuto
PDFs: 10 requests por minuto

Headers de respuesta:
  X-RateLimit-Limit: 100
  X-RateLimit-Remaining: 95
  X-RateLimit-Reset: 1234567890
```

### Formato de Respuestas

#### Respuesta Exitosa
```json
{
  "success": true,
  "data": {
    // Datos específicos del endpoint
  },
  "message": "Operación completada exitosamente",
  "timestamp": "2024-02-08T10:30:00Z"
}
```

#### Respuesta de Error
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Datos de entrada inválidos",
    "details": {
      "field": "quantity",
      "error": "must be greater than 0"
    }
  },
  "timestamp": "2024-02-08T10:30:00Z"
}
```

### Códigos de Error
```yaml
400: Bad Request - Datos inválidos
401: Unauthorized - No autenticado
403: Forbidden - Sin permisos
404: Not Found - Recurso no existe
422: Validation Error - Error de validación
429: Too Many Requests - Rate limit excedido
500: Internal Server Error - Error del servidor
```

## 5. Configuración de Despliegue

### Estructura de Directorios (Producción)
```
/opt/dushi-quote/
├── backend/
│   ├── app/
│   ├── venv/
│   ├── logs/
│   └── .env
├── frontend/
│   ├── dist/
│   └── .env
├── nginx/
│   └── conf.d/
├── scripts/
│   ├── deploy.sh
│   └── backup.sh
└── docker-compose.yml (opcional)
```

### Variables de Entorno

#### Backend (.env)
```bash
# Database
DATABASE_URL=postgresql://user:pass@localhost:5432/dushi_quote

# API
SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=480

# CORS
CORS_ORIGINS=["https://quote.dushi.com"]

# CRM Integration
CRM_API_KEY=your-crm-api-key
CRM_BASE_URL=https://dushi-crm.com/api
N8N_WEBHOOK_URL=https://n8n.dushi.com/webhook

# PDF Generation
PDF_TEMPLATE_PATH=/opt/dushi-quote/templates
PDF_ASSETS_PATH=/opt/dushi-quote/assets

# Logging
LOG_LEVEL=INFO
LOG_FILE=/opt/dushi-quote/logs/app.log
```

#### Frontend (.env)
```bash
VITE_API_BASE_URL=https://quote.dushi.com/api/v1
VITE_APP_NAME=Dushi Quote
VITE_ENV=production
```

### Nginx Configuration
```nginx
server {
    listen 80;
    server_name quote.dushi.com;
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name quote.dushi.com;

    ssl_certificate /etc/ssl/certs/dushi-quote.crt;
    ssl_certificate_key /etc/ssl/private/dushi-quote.key;

    # Frontend
    location / {
        root /opt/dushi-quote/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # Timeouts
        proxy_connect_timeout 60s;
        proxy_send_timeout 60s;
        proxy_read_timeout 60s;
    }

    # Docs
    location /docs {
        proxy_pass http://localhost:8000/docs;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

### Systemd Service
```ini
[Unit]
Description=Dushi Quote API
After=network.target

[Service]
Type=uvicorn
User=dushi
Group=dushi
WorkingDirectory=/opt/dushi-quote/backend
Environment="PATH=/opt/dushi-quote/backend/venv/bin"
EnvironmentFile=/opt/dushi-quote/backend/.env
ExecStart=/opt/dushi-quote/backend/venv/bin/uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers 2
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

## 6. Seguridad

### Autenticación y Autorización
```yaml
JWT Configuration:
  - Algorithm: HS256
  - Secret: 32+ caracteres aleatorios
  - Expiration: 8 horas (480 minutos)
  - Refresh tokens: No implementado (fase 2)

Password Policy:
  - Mínimo 8 caracteres
  - Al menos 1 mayúscula
  - Al menos 1 número
  - Al menos 1 carácter especial
```

### Validación de Entrada
```python
# Ejemplo con Pydantic
from pydantic import BaseModel, validator

class QuoteCreate(BaseModel):
    quantity: int
    pages: int
    final_width: float
    final_height: float

    @validator('quantity', 'pages')
    def must_be_positive(cls, v):
        if v <= 0:
            raise ValueError('must be greater than 0')
        return v

    @validator('final_width', 'final_height')
    def must_be_reasonable(cls, v):
        if v < 1 or v > 100:
            raise ValueError('must be between 1 and 100 cm')
        return v
```

### Headers de Seguridad (Nginx)
```nginx
add_header X-Frame-Options "SAMEORIGIN" always;
add_header X-Content-Type-Options "nosniff" always;
add_header X-XSS-Protection "1; mode=block" always;
add_header Referrer-Policy "strict-origin-when-cross-origin" always;
add_header Content-Security-Policy "default-src 'self'; script-src 'self' 'unsafe-inline'; style-src 'self' 'unsafe-inline';" always;
```

### Backup y Recovery
```yaml
Database:
  - Frequency: Diario
  - Retention: 30 días
  - Storage: Off-site (AWS S3)
  
Files:
  - Configs: Semanal
  - Logs: Rotación diaria
  - PDFs: Backup a demanda

Script de backup:
  pg_dump dushi_quote | gzip > backup_$(date +%Y%m%d).sql.gz
  aws s3 cp backup_*.sql.gz s3://dushi-backups/db/
```

## 7. Monitoreo y Logging

### Estructura de Logs
```python
# Formato de log
{
    "timestamp": "2024-02-08T10:30:00Z",
    "level": "INFO",
    "module": "quotes.router",
    "function": "create_quote",
    "message": "Quote created successfully",
    "data": {
        "quote_id": 456,
        "customer_id": 123
    },
    "duration_ms": 150
}
```

### Métricas a Monitorear
```yaml
Application:
  - Requests por minuto
  - Response time (p50, p95, p99)
  - Error rate
  - Active users
  - Quotes created per day

System:
  - CPU usage
  - Memory usage
  - Disk space
  - Network I/O
  - PostgreSQL connections
```

### Health Check Endpoint
```python
@app.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow(),
        "database": check_db_connection(),
        "version": "1.0.0"
    }
```

### Alertas
```yaml
Critical:
  - Database down
  - Disk space > 90%
  - Error rate > 5%
  - Response time > 5s

Warning:
  - CPU > 80%
  - Memory > 85%
  - Failed logins > 10/min
```

## 8. Consideraciones de Performance

### Optimizaciones de Base de Datos
```sql
-- Índices principales
CREATE INDEX idx_quotes_customer_status ON quotes(customer_id, status);
CREATE INDEX idx_paper_options_quote ON paper_options(quote_id);
CREATE INDEX idx_quote_items_quote ON quote_items(quote_id);

-- Maintenance
VACUUM ANALYZE quotes;
REINDEX TABLE quotes;
```

### Caching
```python
# Ejemplo con Redis (fase 2)
from functools import lru_cache

@lru_cache(maxsize=128)
def get_paper_cost(paper_id: int):
    return db.query(Paper).get(paper_id).cost_per_kg
```

### Paginación
```python
# Standard pagination
@app.get("/quotes")
def list_quotes(page: int = 1, limit: int = 20):
    offset = (page - 1) * limit
    quotes = db.query(Quote).offset(offset).limit(limit).all()
    total = db.query(Quote).count()
    
    return {
        "data": quotes,
        "pagination": {
            "page": page,
            "limit": limit,
            "total": total,
            "pages": ceil(total / limit)
        }
    }
```

### Connection Pooling
```python
# SQLAlchemy configuration
engine = create_engine(
    DATABASE_URL,
    pool_size=10,
    max_overflow=20,
    pool_timeout=30,
    pool_recycle=3600
)
```

### Límites de Recursos
```bash
# Systemd limits
LimitNOFILE=65536
LimitNPROC=4096
MemoryMax=2G
CPUQuota=150%
```

---

**Nota**: Este documento debe mantenerse actualizado con cualquier cambio en la arquitectura o requisitos del sistema. Las versiones deben ser documentadas en el changelog.