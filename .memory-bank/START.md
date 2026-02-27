# 🚀 Guía de Inicio — Litho (lito-dushi)

## Para iniciar un nuevo chat / nuevo equipo

### 1. Clonar el repositorio (si es nuevo equipo)

```bash
git clone https://github.com/TU_USUARIO/lito-dushi.git
cd lito-dushi
```

### 2. Instalar dependencias

```bash
# Backend
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python3 init_db.py   # Inicializar base de datos con datos semilla
cd ..

# Frontend
cd frontend
npm install
cd ..
```

### 3. Levantar el entorno de desarrollo

```bash
# Terminal 1 — Frontend (puerto 3000)
cd frontend && npm run dev

# Terminal 2 — Backend (puerto 8000)
cd backend && source venv/bin/activate
python3 -m uvicorn app.main:app --host 0.0.0.0 --port 8000
```

### 4. Verificar que todo funciona

```bash
# Health check
curl http://localhost:8000/health

# Prueba de cotización
curl -X POST http://localhost:8000/api/v1/quotes/calculate \
  -H "Content-Type: application/json" \
  -d '{
    "reference": "TEST",
    "items": [{"product_type_id": 1, "quantity": 1000, "width_cm": 21.6, "height_cm": 27.9, "colors_front": 4, "colors_back": 4, "pages": 1}],
    "quantities": [1000]
  }'
```

### 5. Acceder a la aplicación

- **Frontend**: http://localhost:3000
- **Backend API Docs**: http://localhost:8000/docs (Swagger UI)

---

## 📋 Contexto del Proyecto

**Sistema de cotización de imprenta** basado en LitoPlan.
- Nombre del repo: **lito-dushi**
- Stack: FastAPI + React/TypeScript + SQLite

Leer el contexto completo en: `.memory-bank/active-context.md`

---

## ✅ Estado Actual (2026-02-27)

### Completado
- Motor de imposición (`backend/core/imposicion.py`)
- Motor de cálculo de costos (`backend/core/calculadora.py`)
- Base de datos: 37 papeles, 1 prensa Heidelberg 72×102, tintas
- REST APIs para: papers, presses, products, clients, laminates, quotes
- Frontend básico con formulario de cotización

### ❌ En desarrollo — PRÓXIMA SESIÓN

#### 1. Post-Prensa y Acabados
Ver especificación: `.memory-bank/post-press-spec.md`

**Pendiente confirmar tarifas con el usuario:**
- Doblado: se cobra **por millar** (confirmado), falta el precio
- Encuadernación grapa / fresado / wire-o: precio por confirmar
- Laminado: unidad de cobro por confirmar
- Troquelado: precio + herramental por confirmar

**Tablas de BD a crear:**
- `folding_types` — tipos de doblez + costo por millar
- `binding_types` — tipos de encuadernación + costo
- `finishing_types` — actualizar tabla existente

#### 2. Impresos Paginados (revistas, libros, catálogos)
Ver especificación: `.memory-bank/paginated-printing-spec.md`

**Lo que falta implementar:**
- Modelo `InteriorSection` — hasta 3 papeles diferentes en interiores
- Modelo `BindingType` — tipos y costos de encuadernación
- Actualizar `calculadora.py` para calcular portada + secciones interiores independientemente
- Nuevo endpoint que soporte `interior_sections[]` y `cover_paper_id`
- Frontend: formulario de secciones, interiores y encuadernación

---

## 📁 Archivos Clave

| Archivo | Descripción |
|---------|-------------|
| `backend/core/imposicion.py` | Algoritmo de cabida (piezas por pliego) |
| `backend/core/calculadora.py` | Motor de cálculo de costos |
| `backend/core/optimizador.py` | Selección óptima de papel |
| `backend/app/routes/quotes.py` | Endpoint de cotización |
| `backend/app/models.py` | Modelos SQLAlchemy |
| `backend/app/schemas.py` | Esquemas Pydantic |
| `backend/init_db.py` | Datos iniciales |
| `frontend/src/components/QuoteForm.tsx` | Formulario de cotización |
| `.memory-bank/active-context.md` | Estado actual completo |
| `.memory-bank/post-press-spec.md` | Spec de post-prensa (NUEVO) |
| `.memory-bank/product-types-spec.md` | Spec de tipos de producto |
| `.memory-bank/paginated-printing-spec.md` | Spec de impresos paginados |

---

## ❓ Preguntas para la próxima sesión

Al iniciar la siguiente sesión, preguntar al usuario:

1. ¿Cuánto cobras por millar de doblado simple (1 doblez)?
2. ¿Cuánto cobras por millar de doblado tríptico (2 dobleces)?
3. ¿Cuánto cobras por millar de encuadernación a grapa? ¿Incluye corte triple?
4. ¿Haces fresado en tu imprenta o lo subcontratas?
5. ¿El laminado lo cobras por m² o por pieza/millar?
6. ¿Tienes troquelado? ¿El cliente paga el troquel?
