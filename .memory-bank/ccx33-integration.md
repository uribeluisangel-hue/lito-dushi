# Dushi Quote - Integración en CCX33 Existente

## Análisis de Recursos

### Especificaciones del Servidor
```yaml
Servidor: Hetzner CCX33
CPU: 8 vCPU (dedicados, no compartidos)
RAM: 32GB DDR4
Storage: 240GB NVMe SSD
Network: 1 Gbps
Costo: ~€30/mes (~$33 USD/mes)
Ubicación: Ashburn, VA (USA) o Nuremberg (DE)
```

### Recursos Actuales (CRM-ERP + Website)
```yaml
Uso Estimado:
  CPU: 2-3 vCPU (25-38%)
  RAM: 8-12GB (25-38%)
  Storage: 40-60GB (17-25%)
  PostgreSQL: 1 instancia
  Node.js: 1-2 procesos
  Nginx: 1 proceso
```

### Recursos Disponibles para Dushi Quote
```yaml
Recursos Libres:
  CPU: 5-6 vCPU (62-75% disponible)
  RAM: 20-24GB (62-75% disponible)
  Storage: 180-200GB (75-83% disponible)

Conclusión: ✅ **MÁS QUE SUFICIENTE**
```

## Arquitectura de Integración

### Diagrama de Despliegue
```mermaid
graph TB
    subgraph "CCX33 - 8 vCPU / 32GB RAM"
        subgraph "CRM-ERP (Existente)"
            CRM[Node.js CRM<br/>Puerto 3000]
            CRMDB[(PostgreSQL CRM<br/>Base: crm_db)]
        end
        
        subgraph "Dushi Quote (Nuevo)"
            API[FastAPI Quote<br/>Puerto 8000]
            QUOTEDB[(PostgreSQL Quote<br/>Base: quote_db)]
            WORKER[Worker PDF<br/>Puerto 8001]
        end
        
        subgraph "Website (Existente)"
            WEB[Static Website<br/>Puerto 80/443]
        end
        
        subgraph "Proxy Layer"
            NGINX[Nginx<br/>Puerto 80/443]
        end
        
        subgraph "Cache & Sessions"
            REDIS[(Redis<br/>Opcional Fase 2)]
        end
    end
    
    Internet --> NGINX
    NGINX --> WEB
    NGINX --> CRM
    NGINX --> API
    NGINX --> WORKER
    
    API --> QUOTEDB
    CRM --> CRMDB
    API --> CRMDB[Acceso ocasional]
```

### Configuración de Puertos
```yaml
Puerto 80: Nginx (HTTP)
Puerto 443: Nginx (HTTPS)
Puerto 3000: CRM-ERP (Node.js)
Puerto 8000: Dushi Quote API (FastAPI)
Puerto 8001: PDF Worker (FastAPI)
Puerto 5432: PostgreSQL (CRM)
Puerto 5433: PostgreSQL (Quote) - Opcional, puede usar misma instancia
Puerto 6379: Redis (Fase 2)
```

### Configuración de Nginx
```nginx
# /etc/nginx/sites-available/dushi-quote
upstream crm_backend {
    server 127.0.0.1:3000;
}

upstream quote_api {
    server 127.0.0.1:8000;
}

upstream pdf_worker {
    server 127.0.0.1:8001;
}

server {
    listen 80;
    server_name dushi.com www.dushi.com;
    
    # Website estático
    location / {
        root /var/www/dushi-website;
        try_files $uri $uri/ /index.html;
    }
}

server {
    listen 80;
    server_name crm.dushi.com;
    
    # CRM-ERP
    location / {
        proxy_pass http://crm_backend;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}

server {
    listen 80;
    server_name quote.dushi.com;
    
    # Dushi Quote API
    location /api {
        proxy_pass http://quote_api;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
    
    # Dushi Quote Frontend
    location / {
        root /opt/dushi-quote/frontend/dist;
        try_files $uri $uri/ /index.html;
    }
    
    # PDF Worker
    location /pdf {
        proxy_pass http://pdf_worker;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
}
```

## Configuración de Base de Datos

### Opción A: Base de Datos Separada (RECOMENDADA)
```bash
# Crear nueva base de datos para Dushi Quote
sudo -u postgres createdb quote_db
sudo -u postgres createuser quote_user --pwprompt

# Asignar permisos
sudo -u postgres psql -c "GRANT ALL PRIVILEGES ON DATABASE quote_db TO quote_user;"
```

**Ventajas:**
- ✅ Aislamiento completo
- ✅ Backup independiente
- ✅ No afecta performance del CRM
- ✅ Migración fácil si crece

**Desventajas:**
- ⚠️ 200MB adicionales de RAM
- ⚠️ Configuración extra

### Opción B: Misma Base de Datos
```bash
# Usar base de datos existente del CRM
# Crear schema separado
sudo -u postgres psql -d crm_db -c "CREATE SCHEMA quote;"
```

**Ventajas:**
- ✅ Menor uso de RAM
- ✅ Backup único
- ✅ Configuración más simple

**Desventajas:**
- ❌ Riesgo de afectar CRM
- ❌ Backup más grande
- ❌ Menos flexibilidad

## Uso de Recursos Estimado

### Con Base de Datos Separada
```yaml
Total Usage:
  CPU: 3-4 vCPU (38-50% de 8 vCPU)
  RAM: 10-14GB (31-44% de 32GB)
  Storage: 50-70GB (21-29% de 240GB)
  
Breakdown:
  CRM-ERP: 2-3 vCPU, 8-10GB RAM
  Dushi Quote: 1 vCPU, 2-4GB RAM
  PostgreSQL (2 instancias): 0.5 vCPU, 2GB RAM
  Nginx: 0.1 vCPU, 0.5GB RAM
  Sistema: 0.4 vCPU, 1GB RAM
```

### Con Misma Base de Datos
```yaml
Total Usage:
  CPU: 2.5-3.5 vCPU (31-44% de 8 vCPU)
  RAM: 8-12GB (25-38% de 32GB)
  Storage: 45-65GB (19-27% de 240GB)
```

## Seguridad y Aislamiento

### Usuarios del Sistema
```bash
# Usuario para Dushi Quote (no usar root)
sudo useradd -m -s /bin/bash dushi-quote
sudo usermod -aG sudo dushi-quote

# Permisos limitados
sudo chown -R dushi-quote:dushi-quote /opt/dushi-quote
sudo chmod 755 /opt/dushi-quote
```

### Firewall (UFW)
```bash
# Permitir solo puertos necesarios
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw allow 5432/tcp  # PostgreSQL (solo local)
sudo ufw enable
```

### SELinux/AppArmor
```bash
# Verificar estado
sudo aa-status

# Si está activo, crear perfil para Dushi Quote
sudo aa-genprof /opt/dushi-quote/backend/venv/bin/uvicorn
```

## Backup Strategy

### Backup Consolidado
```bash
#!/bin/bash
# /opt/backup/dushi-full-backup.sh

DATE=$(date +%Y%m%d)
BACKUP_DIR="/backup/$DATE"
mkdir -p $BACKUP_DIR

# Backup CRM Database
echo "Backing up CRM database..."
sudo -u postgres pg_dump crm_db | gzip > $BACKUP_DIR/crm_db.sql.gz

# Backup Quote Database
echo "Backing up Quote database..."
sudo -u postgres pg_dump quote_db | gzip > $BACKUP_DIR/quote_db.sql.gz

# Backup archivos CRM
echo "Backing up CRM files..."
tar -czf $BACKUP_DIR/crm_files.tar.gz /opt/crm-erp/uploads

# Backup archivos Quote
echo "Backing up Quote files..."
tar -czf $BACKUP_DIR/quote_files.tar.gz /opt/dushi-quote/uploads

# Backup configuraciones
echo "Backing up configurations..."
tar -czf $BACKUP_DIR/configs.tar.gz /etc/nginx /opt/crm-erp/.env /opt/dushi-quote/.env

# Subir a S3
echo "Uploading to S3..."
aws s3 sync $BACKUP_DIR s3://dushi-backups/full/$DATE/

# Cleanup (keep 7 days)
find /backup/ -type d -mtime +7 -exec rm -rf {} \;

echo "Backup completed: $DATE"
```

### Cron Job
```bash
# Ejecutar diario a 3 AM
0 3 * * * /opt/backup/dushi-full-backup.sh >> /var/log/backup.log 2>&1
```

## Monitoreo Consolidado

### Netdata (Monitoriza todo)
```bash
# Instalar Netdata
bash <(curl -Ss https://my-netdata.io/kickstart.sh)

# Dashboard: http://your-server:19999
# Monitorea: CPU, RAM, Disk, Network, PostgreSQL, Nginx
```

### UptimeRobot (Monitoreo externo)
```yaml
Monitores:
  - Website: https://dushi.com
  - CRM: https://crm.dushi.com
  - Quote API: https://quote.dushi.com/api/health
  - Quote Frontend: https://quote.dushi.com
  
Alertas: Email, Telegram, Slack
Intervalo: 5 minutos
```

## Plan de Migración

### Fase 1: Preparación (1 día)
- [ ] Crear usuario `dushi-quote`
- [ ] Instalar Python 3.11 y Node.js 20
- [ ] Crear base de datos `quote_db`
- [ ] Configurar Nginx (sin activar)
- [ ] Setup backup scripts

### Fase 2: Despliegue (1 día)
- [ ] Clonar repositorio Dushi Quote
- [ ] Instalar dependencias backend
- [ ] Instalar dependencias frontend
- [ ] Configurar variables de entorno
- [ ] Ejecutar migraciones de base de datos
- [ ] Build frontend

### Fase 3: Testing (1 día)
- [ ] Test en localhost
- [ ] Test con dominio interno
- [ ] Test integración CRM
- [ ] Test generación PDF
- [ ] Test backups

### Fase 4: Go Live (1 día)
- [ ] Activar Nginx config
- [ ] SSL certificates (Let's Encrypt)
- [ ] DNS update
- [ ] Monitorizar logs
- [ ] Verificar backups

## Ventajas de Integrar en CCX33

### ✅ **Costo**: $0 adicional (ya pagas el servidor)
### ✅ **Performance**: Recursos sobrados (usarás solo 30-40%)
### ✅ **Mantenimiento**: Un solo servidor que administrar
### ✅ **Backups**: Un script para todo
### ✅ **Monitoreo**: Dashboard único
### ✅ **Seguridad**: Un firewall, un sistema de logs
### ✅ **Networking**: Comunicación local entre servicios (rápida)
### ✅ **Escalabilidad**: CCX33 soporta hasta 50-80 usuarios totales

## Riesgos y Mitigación

### ⚠️ Riesgo: Un servicio afecta a los otros
**Mitigación:**
- Límites de recursos con systemd
- Monitoreo de uso por proceso
- Alertas si algún servicio consume >70% recursos

```ini
# /etc/systemd/system/dushi-quote.service
[Service]
CPUQuota=150%
MemoryMax=4G
```

### ⚠️ Riesgo: Fallo del servidor afecta todo
**Mitigación:**
- Backups diarios a S3
- Snapshot del servidor semanal
- Plan de disaster recovery documentado

### ⚠️ Riesgo: Conflictos de puertos
**Mitigación:**
- Documentar todos los puertos usados
- Usar reverse proxy (Nginx) para todo
- Configurar firewall estricto

## Recomendación Final

### ✅ **INTEGRAR EN CCX33 ES LA MEJOR OPCIÓN**

**Justificación:**
1. **Recursos sobrados**: Usarás solo 30-40% del servidor
2. **Costo $0**: No pagas nada adicional
3. **Performance excelente**: Comunicación local entre servicios
4. **Mantenimiento simple**: Un servidor, un backup, un monitor
5. **Escalable**: CCX33 soporta crecimiento hasta 50-80 usuarios totales
6. **Seguridad**: Aislamiento adecuado con usuarios y permisos

**Setup recomendado:**
- ✅ Base de datos separada (`quote_db`)
- ✅ Usuario dedicado (`dushi-quote`)
- ✅ Límites de recursos con systemd
- ✅ Backup consolidado
- ✅ Monitoreo unificado

**Estimación de recursos finales:**
- CPU: 38-50% de 8 vCPU
- RAM: 31-44% de 32GB
- Storage: 21-29% de 240GB

**Tiempo de implementación**: 3-4 días
**Riesgo**: Bajo (recursos sobrados, configuración estándar)
**Costo adicional**: $0

---

**¿Deseas que proceda con la creación de scripts de provisionamiento específicos para integrar Dushi Quote en tu CCX33 existente?**