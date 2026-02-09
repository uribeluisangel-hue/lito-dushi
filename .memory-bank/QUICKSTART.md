# Dushi Quote - Quick Start Guide

## 🚀 Iniciar Sistema para Pruebas Visuales

### Paso 1: Iniciar Base de Datos (1 minuto)

```bash
cd shared
docker-compose up -d
```

Verifica que está corriendo:
```bash
docker ps
# Deberías ver: dushi-quote-db
```

### Paso 2: Iniciar Backend (1 minuto)

**Terminal 1:**
```bash
cd backend
./start-dev.sh
```

Verifica que inició:
-
