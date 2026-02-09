# 🚀 INSTRUCCIONES PARA VER EL SISTEMA FUNCIONANDO

## **Fecha:** 2026-02-08
**Propósito:** Guía práctica para ejecutar y probar el sistema Production Details

---

## **📋 REQUISITOS PREVIOS**

### **1. Docker y Docker Compose instalados**
```bash
docker --version
docker-compose --version
```

### **2. Node.js y npm instalados**
```bash
node --version
npm --version
```

### **3. Python 3.11+ instalado**
```bash
python3 --version
```

---

## **🚀 PASO 1: INICIAR BACKEND**

### **Opción A: Docker (Recomendado)**

```bash
cd /Users/luisuribe/Desktop/Litho/shared
docker-compose up
```

**Verifica que está corriendo:**
- Deberías ver: `PostgreSQL init process complete; ready for start up.`
- Luego: `Uvicorn running on http://0.0.0.0:8000`

**Para detener:** `Ctrl + C`

### **Opción B: Local**

```bash
cd /Users/luisuribe/Desktop/Litho/backend
./start-dev.sh
```

**Verifica que está corriendo:**
- Deberías ver: `Uvicorn running on http://0.0.0.0:8000`

**Para detener:** `Ctrl + C`

---

## **🚀 PASO 2: INICIAR FRONTEND**

En una **NUEVA TERMINAL** (mantén la del backend corriendo):

```bash
cd /Users/luisuribe/Desktop/Litho/frontend
npm run dev
```

**Verifica que está corriendo:**
- Deberías ver: `Vite dev server running at: http://localhost:3000`

**Para detener:** `Ctrl + C`

---

## **🚀 PASO 3: CREAR COTIZACIÓN DE PRUEBA**

### **Opción A: Usando cURL (más rápido)**

```bash
curl -X POST http://localhost:8000/quotes/paginated \
  -H "Content-Type: application/json" \
  -d '{
    "customer_id": 1,
    "title": "Revista 2,000 Ejemplo",
    "quantity": 2000,
    "pages": 16,
    "final_width": 21.0,
    "final_height": 29.7,
    "colors": "4/4",
    "cover_paper_id": 1,
    "interior_paper_id": 2,
    "binding_type": "saddle-stitch",
    "cover_finishings": [],
    "interior_finishings": [],
    "delivery_date": "2026-02-15"
  }'
```

**Respuesta esperada (ejemplo):**
```json
{
  "id": 1,
  "customer_id": 1,
  "title": "Revista 2,000 Ejemplo",
  "quantity": 2000,
  "pages": 16,
  "colors": "4/4",
  "status": "calculated",
  "total_cost": 45000.00,
  "production_details": {
    "sheet_layout": {
      "pages_per_sheet": 8,
      "layout_efficiency": 85.0,
      "sheets_to_print": 32000,
      "sheets_to_buy": 33600,
      "waste_sheets": 1600,
      "waste_percentage": 5.0
    },
    "plates": {
      "cover": {
        "section": "cover",
        "colors_front": 4,
        "colors_back": 4,
        "plates_count": 8,
        "pages": 4,
        "faces": 2
      },
      "interior": {
        "section": "interior",
        "colors_front": 4,
        "colors_back": 4,
        "plates_count": 24,
        "signatures": 4,
        "pages_per_signature": 16,
        "faces": 8
      },
      "total": 32
    },
    "impressions": {
      "cover": {
        "total_sheets": 32000,
        "colors_front": 4,
        "colors_back": 4,
        "impressions_front": 128000,
        "impressions_back": 128000,
        "total_impressions": 256000,
        "thousands_front": 128.0,
        "thousands_back": 128.0,
        "total_thousands": 256.0
      },
      "interior": { ... },
      "total_thousands": 256.0
    },
    "changes": {
      "cover": { ... },
      "interior": { ... },
      "total_changes": 52,
      "total_change_cost": 2600.0
    },
    "summary": {
      "quantity": 2000,
      "total_pages": 16,
      "colors_config": "4/4",
      "total_plates": 32,
      "total_impressions_thousands": 256.0,
      "total_change_cost": 2600.0
    }
  }
}
```

**Importante:** Guarda el `id` que te devuelve (ejemplo: `1`)

### **Opción B: Usando Postman**

1. Crea una nueva request
2. **Method:** POST
3. **URL:** `http://localhost:8000/quotes/paginated`
4. **Body:** JSON (raw)
5. **Headers:** `Content-Type: application/json`
6. Usa el mismo JSON que en la Opción A

---

## **👁️ PASO 4: VER LOS RESULTADOS**

Abre tu navegador en:

```
http://localhost:3000/quotes/1/results
```

*(Reemplaza `1` con el ID que guardaste del paso 3)*

---

## **📊 QUÉ VAS A VER**

### **Sección: "Detalles Técnicos de Producción"** (NUEVA - al final de la página)

```
📄 PLANCHAS DE IMPRESIÓN
├─ Portadas: 8 planchas (4 CMYK × 2 caras)
├─ Interiores: 24 planchas (4 CMYK × 2 caras × 4 firmas)
└─ Total: 32 planchas

🎨 IMPRESIONES
├─ Total: 256.0 miles de impresiones
└─ Hojas a imprimir: 32,000

🔄 CAMBIOS DE PLANCHA
├─ Total cambios: 52
├─ Costo por cambio: $50.00 MXN
└─ Costo total: $2,600.00 MXN

📊 RESUMEN
├─ Cantidad: 2,000 revistas
├─ Páginas totales: 16
├─ Configuración: 4/4
├─ Planchas totales: 32
├─ Impresiones (miles): 256.0
└─ Costo cambios: $2,600.00
```

---

## **🔧 AJUSTES FINOS COMUNES**

### **1. Cambiar costo por cambio de plancha**

**Archivo:** `backend/app/services/calculation_service.py:461`

```python
# Original
cost_per_change = 50.0

# Cambiar a
cost_per_change = 75.0  # Más caro
```

**Prueba:** Vuelve a crear cotización → Costo total cambios aumenta

---

### **2. Cambiar frecuencia de cambios (5,000 hojas)**

**Archivo:** `backend/app/services/calculation_service.py:459`

```python
# Original
changes_per_color = max(1, sheets_to_print / 5000)

# Cambiar a (más frecuente)
changes_per_color = max(1, sheets_to_print / 3000)
```

**Prueba:** Con 32,000 hojas → 88 cambios (vs 52 originales)

---

### **3. Cambiar tamaño de firma (signatures)**

**Archivo:** `backend/app/services/calculation_service.py:361`

```python
# Original
pages_per_signature = 16

# Cambiar a (más firmas, más planchas)
pages_per_signature = 8
```

**Prueba:** Con 64 páginas → 8 firmas → más planchas

---

### **4. Formato de números en frontend**

**Archivo:** `frontend/src/components/ProductionDetailPanel.tsx`

Busca líneas como:
```typescript
{sheets_to_print.toLocaleString()}
```

Cambia a:
```typescript
{sheets_to_print.toFixed(2)}  // 2 decimales siempre
```

---

### **5. Agregar tooltips explicativos**

**Archivo:** `frontend/src/components/ProductionDetailPanel.tsx`

```typescript
import { Tooltip } from '@mui/material';

<Tooltip title="Número total de planchas necesarias">
  <Typography>
    Planchas totales: <strong>{plates.total}</strong>
  </Typography>
</Tooltip>
```

---

## **🐛 SOLUCIÓN DE PROBLEMAS**

### **Problema: Backend no responde**

**Solución:**
```bash
# Verificar si el puerto 8000 está ocupado
lsof -i :8000

# Matar proceso si es necesario
kill -9 <PID>

# Reiniciar
docker-compose up
```

### **Problema: Frontend no muestra el panel**

**Verifica:**
1. Abre consola del navegador (F12)
2. Ve a "Network" tab
3. Busca la llamada a `/quotes/{id}`
4. Verifica que `production_details` no sea `null`

**Si es null:** El backend no está calculando. Reinicia el backend.

### **Problema: Cálculos incorrectos**

**Valida:**
```bash
cd backend
python3 tests/test_runner.py
```

Si falla, revisa el error específico.

---

## **📸 DOCUMENTACIÓN VISUAL**

**Cuando tengas todo funcionando, captura:**

1. **Pantalla completa de QuoteResults** - Para ver el contexto
2. **Zoom en "Detalles Técnicos de Producción"** - Para ver detalles
3. **Consola del navegador (Network tab)** - Para ver la respuesta JSON

Guarda estas imágenes como referencia para futuras validaciones.

---

## **✅ VALIDACIÓN RÁPIDA**

Si solo quieres verificar que todo funciona:

```bash
# 1. Tests
cd backend && python3 tests/test_runner.py

# 2. Backend responde
curl http://localhost:8000/health || echo "Backend no responde"

# 3. Frontend responde
curl -s http://localhost:3000 | head -5 || echo "Frontend no responde"
```

---

## **🎯 PRÓXIMOS PASOS DESPUÉS DE VERLO FUNCIONAR**

1. **Validar con operador real** - Que confirme los números
2. **Probar diferentes configuraciones:**
   - 4/1 colores (más barato)
   - 1/1 colores (blanco y negro)
   - Diferentes cantidades (100, 500, 5,000)
3. **Ajustar UI según feedback:**
   - Colores, tamaños, posición
   - Información adicional
   - Tooltips más descriptivos
4. **Optimizar performance** si es necesario
5. **Preparar para producción** en CCX33

---

## **💡 TIP PROFESIONAL**

Guarda esta cotización de prueba como **"Cotización de Referencia - 2,000 revistas"** para siempre tener un benchmark.

Usa el ID para pruebas futuras:
```bash
# Guarda el ID
echo "1" > ~/ultima_cotizacion_prueba.txt

# Usa en futuras pruebas
QUOTE_ID=$(cat ~/ultima_cotizacion_prueba.txt)
curl http://localhost:8000/quotes/$QUOTE_ID
```

---

## **⏱️ TIEMPO ESTIMADO**

- **Iniciar backend:** 2-3 minutos (Docker)
- **Iniciar frontend:** 1-2 minutos
- **Crear cotización:** 30 segundos
- **Ver resultados:** Inmediato

**Total:** ~5 minutos para ver todo funcionando

---

**¿Listo para empezar?** Solo necesitas tener Docker corriendo y ejecutar los comandos del Paso 1 y 2. En 5 minutos verás el sistema completo en acción.