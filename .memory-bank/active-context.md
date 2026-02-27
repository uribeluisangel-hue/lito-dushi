# Litho — Estado Actual del Proyecto

## 📅 Fecha última actualización: 2026-02-27

## 🎯 Objetivo
Sistema de cotización de imprenta basado en LitoPlan con FastAPI + React + SQLite/PostgreSQL.
Nombre del repositorio GitHub: **lito-dushi**

---

## Stack Tecnológico

### Backend (Python + FastAPI)
- **Puerto**: 8000
- **Framework**: FastAPI 0.109.0
- **ORM**: SQLAlchemy 2.0.25
- **Base de datos**: SQLite (desarrollo)
- **Virtualenv**: `backend/venv/`

### Frontend (React + TypeScript)
- **Puerto**: 3000
- **Framework**: Vite + React
- **UI**: Material UI

---

## Servicios Activos

```bash
# Backend (Terminal 3)
cd backend && source venv/bin/activate
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000

# Frontend (Terminal 1)
cd frontend && npm run dev
```

---

## APIs Disponibles

### Endpoints de Cotización
- `POST /api/v1/quotes/calculate` - Calcular cotización
- `POST /api/v1/quotes/` - Guardar cotización
- `GET /api/v1/quotes/` - Listar cotizaciones
- `GET /api/v1/quotes/{id}` - Obtener cotización

### Catálogos
- `GET /api/v1/papers/` - Catálogo de papeles (37 papeles)
- `GET /api/v1/presses/` - Prensas disponibles
- `GET /api/v1/products/` - Tipos de productos (6)
- `GET /api/v1/laminates/` - Laminados
- `GET /api/v1/clients/` - Clientes

---

## Datos en Base de Datos

### Papeles (37 total)
- **Impresión**: 17 papeles (couche, bond, SBS, opalina)
- **Adhesivos**: 20 papeles autoadhesivos

### Prensa
- Heidelberg Speedmaster 72×102 (68×98 cm área imprimible)

### Tintas
- Tinta Policromía CMYK ($320/kg)
- Tinta Negro Texto ($180/kg)

### Productos
- Volante, Flyer Doble, Revista, Libro, Catálogo, Tarjeta

---

## Lógica de Impresión (ACTUAL)

### Cálculo de Imposición
```
1. calcular_cabida()       → piezas por pliego
2. calcular_num_formas()   → cambios de plancha
3. calcular_pliegos()      → producción + merma
4. calcular_planchas()     → número de planchas
5. calcular_tiros_prensa() → pasadas totales
```

### Costo de Impresión
```
costo = (pliegos_producción / 1000) × colores × precio_millar
```

### Costos Incluidos (impresos NO paginados)
- Papel (con merma)
- Planchas (cambios)
- Impresión (tiro + retiro)
- Acabados (opcional)
- Laminado (opcional)

---

## ✅ Completado

1. Motor de imposición — cabida, formas, pliegos, planchas, tiros
2. Motor de costos — papel + planchas + impresión + acabados + laminado
3. Base de datos — 37 papeles, 1 prensa Heidelberg 72×102, tintas CMYK/negro
4. REST APIs — papers, presses, products, clients, laminates, quotes
5. Frontend básico — QuoteForm, QuoteHistory, Settings

---

## ❌ Pendiente: Impresos Paginados + Post-Prensa

### Impresos Paginados (revistas, libros, catálogos)
El sistema actual NO soporta:
1. **Modelo de Secciones de Interiores** — hasta 3 tipos de papel diferentes
2. **Modelo de Portada** — papel diferente, impresión independiente
3. **Tipos de Encuadernación** — Grapa, Fresado, Wire-O, Cosido
4. **Costos de Encuadernación** — costo por tipo + cantidad

### Procesos de Post-Prensa (NUEVO — sesión 2026-02-27)
Ver especificación completa en: `.memory-bank/post-press-spec.md`

**Datos clave confirmados con el usuario:**
- **Doblado**: se cobra **por millar de piezas**
- **Encuadernación grapa, fresado, wire-o**: pendiente confirmar tarifa
- **Acabados (laminado, barniz UV)**: pendiente confirmar unidad de cobro

---

## 📁 Estructura del Proyecto (REAL)

```
Litho/
├── backend/
│   ├── app/
│   │   ├── routes/          # Endpoints API (papers, presses, products, clients, laminates, quotes)
│   │   ├── models.py        # Modelos SQLAlchemy
│   │   ├── models_production.py
│   │   ├── schemas.py       # Esquemas Pydantic
│   │   ├── documents.py     # Generación de documentos
│   │   ├── database.py      # Conexión DB
│   │   ├── config.py        # Configuración
│   │   └── main.py          # FastAPI app
│   ├── core/
│   │   ├── imposicion.py    # Algoritmo de cabida
│   │   ├── calculadora.py   # Cálculo de costos
│   │   └── optimizador.py   # Selección óptima de papel
│   ├── init_db.py           # Datos iniciales
│   └── run_server.py        # Script de arranque
├── frontend/
│   └── src/
│       ├── components/      # QuoteForm, QuoteHistory, Settings
│       ├── api/             # Llamadas API (index.ts)
│       └── types/           # Tipos TypeScript (api.ts)
├── database/
│   ├── schema.sql           # Esquema DB
│   ├── seed_data.sql        # Datos semilla
│   └── papers_data.sql      # Datos de papeles
└── .memory-bank/            # Contexto del proyecto
```

---

## 🚀 Próximos Pasos (ordenados por prioridad)

1. **Confirmar tarifas de post-prensa** con el usuario:
   - Costo por millar de doblado (simple, tríptico, acordeón)
   - Costo de encuadernación grapa / fresado / wire-o
   - Costo de laminado (¿por m²?)
   - Costo de troquelado + herramental

2. **Implementar modelos de post-prensa en BD**:
   - Tabla `folding_types` — tipos de doblez y costo por millar
   - Tabla `binding_types` — tipos de encuadernación y costo
   - Tabla `finishing_types` — actualizando tabla existente

3. **Implementar impresos paginados** en backend:
   - Modelo `InteriorSection`
   - Cálculo independiente por sección
   - Endpoint `POST /api/v1/quotes/calculate` extendido

4. **Frontend paginados** — formulario de secciones e interiores

---

## 📝 Especificaciones de Referencia

| Archivo | Descripción |
|---------|-------------|
| `.memory-bank/product-types-spec.md` | Tipos de productos (paginados / no paginados) |
| `.memory-bank/paginated-printing-spec.md` | Especificación técnica de impresos paginados |
| `.memory-bank/post-press-spec.md` | **NUEVO** Procesos de post-prensa y encuadernación |
| `plans/logica-calculo.md` | Lógica de cálculo Litoplan |
| `plans/arquitectura.md` | Arquitectura general del sistema |
