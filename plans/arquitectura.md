# Plan de Arquitectura: Sistema de Cotización para Imprenta (Litho)

## 1. Visión General del Sistema

**Litho** es un sistema web de cotización para artes gráficas que replica las funcionalidades core de LitoPlan, construido sobre **FastAPI + React + PostgreSQL**. Es el primer módulo de un futuro ERP para imprenta.

### Alcance del MVP
- Cotización de impresos paginados (libros, revistas, catálogos)
- Cotización de volantes/flyers
- Gestión de listas de precios (papeles, prensas, tintas, productos)
- Gestión de clientes
- Exportación de cotización a PDF

---

## 2. Estructura del Proyecto

```
litho/
├── backend/
│   ├── app/
│   │   ├── main.py                  # Punto de entrada FastAPI
│   │   ├── config.py                # Variables de entorno y configuración
│   │   ├── database.py              # Conexión SQLAlchemy
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   ├── deps.py              # Dependencias (DB session, auth futuro)
│   │   │   └── routes/
│   │   │       ├── quotes.py        # Cotizaciones
│   │   │       ├── papers.py        # Catálogo de papeles
│   │   │       ├── presses.py       # Prensas/máquinas
│   │   │       ├── inks.py          # Tintas
│   │   │       ├── products.py      # Productos y acabados
│   │   │       └── clients.py       # Clientes
│   │   ├── core/                    # Motor de cálculo (biblioteca independiente)
│   │   │   ├── __init__.py
│   │   │   ├── imposicion.py        # Algoritmos de montaje/imposición
│   │   │   ├── calculadora.py       # Cálculo de costos por componente
│   │   │   └── optimizador.py       # Optimización de combinaciones
│   │   ├── models/                  # Modelos SQLAlchemy
│   │   │   ├── __init__.py
│   │   │   ├── paper.py
│   │   │   ├── press.py
│   │   │   ├── ink.py
│   │   │   ├── product.py
│   │   │   ├── client.py
│   │   │   └── quote.py
│   │   └── schemas/                 # Esquemas Pydantic
│   │       ├── __init__.py
│   │       ├── paper.py
│   │       ├── press.py
│   │       ├── quote.py
│   │       └── client.py
│   ├── tests/
│   │   ├── test_imposicion.py
│   │   ├── test_calculadora.py
│   │   └── test_api.py
│   ├── requirements.txt
│   ├── alembic/                     # Migraciones de BD
│   └── .env.example
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── api/                     # Clientes HTTP (axios)
│   │   │   ├── quotes.ts
│   │   │   ├── papers.ts
│   │   │   └── clients.ts
│   │   ├── components/
│   │   │   ├── QuoteForm/           # Formulario de cotización
│   │   │   ├── QuoteResults/        # Resultados y montajes
│   │   │   ├── PriceLists/          # CRUD listas de precios
│   │   │   └── Clients/             # Gestión de clientes
│   │   ├── pages/
│   │   │   ├── NewQuote.tsx
│   │   │   ├── QuoteHistory.tsx
│   │   │   └── Settings.tsx
│   │   └── types/                   # TypeScript interfaces
│   ├── package.json
│   └── tsconfig.json
├── database/
│   ├── schema.sql                   # Esquema completo
│   ├── papers_data.sql              # Datos iniciales de papeles
│   └── seed_data.sql                # Datos de configuración base
├── docker-compose.yml
└── README.md
```

---

## 3. Modelo de Datos (PostgreSQL)

### 3.1 Tablas de Configuración (Listas de Precios)

```sql
-- Prensas/Máquinas de impresión
CREATE TABLE presses (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    max_width_cm DECIMAL(6,2) NOT NULL,       -- Ancho máximo de papel
    max_height_cm DECIMAL(6,2) NOT NULL,      -- Alto máximo de papel
    print_width_cm DECIMAL(6,2) NOT NULL,     -- Área imprimible ancho
    print_height_cm DECIMAL(6,2) NOT NULL,    -- Área imprimible alto
    grip_cm DECIMAL(4,2) DEFAULT 2.0,         -- Pinza
    gutter_cm DECIMAL(4,2) DEFAULT 0.6,       -- Medianil
    cut_guide_cm DECIMAL(4,2) DEFAULT 1.0,    -- Guía de corte
    colors INT NOT NULL DEFAULT 4,            -- Número de colores máx
    price_per_thousand DECIMAL(10,2),         -- Precio por millar de tiros
    price_per_hour DECIMAL(10,2),             -- Precio por hora (alternativo)
    sheets_per_hour INT DEFAULT 8000,         -- Velocidad de impresión
    min_waste_sheets INT DEFAULT 150,         -- Mínimo de desperdicio por cara
    waste_percentage DECIMAL(5,4) DEFAULT 0.10, -- % adicional de desperdicio
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Papeles (tabla ya creada, extender con campos faltantes)
ALTER TABLE papers ADD COLUMN IF NOT EXISTS absorption_code INT DEFAULT 1;
-- 0=periódico, 1=bond, 2=recubierto (para cálculo de tinta)

-- Tintas
CREATE TABLE inks (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price_per_kg DECIMAL(10,2) NOT NULL,
    consumption_kg_per_thousand DECIMAL(8,4) NOT NULL, -- kg por millar de pliegos
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Tipos de Productos (con sus acabados configurados)
CREATE TABLE product_types (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,         -- ej: "Revista", "Libro", "Volante"
    category VARCHAR(50) NOT NULL,      -- 'paginated' | 'flyer' | 'card'
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE
);

-- Acabados por Producto
CREATE TABLE product_finishings (
    id SERIAL PRIMARY KEY,
    product_type_id INT REFERENCES product_types(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,         -- ej: "Alce Revista", "Pliegue"
    billing_unit VARCHAR(50) NOT NULL,  -- 'per_thousand' | 'per_copy' | 'per_sheet' | 'global'
    price DECIMAL(10,2) NOT NULL,
    price_per_hour DECIMAL(10,2),       -- Precio por hora (si cobra por tiempo)
    units_per_hour INT,                 -- Estándar de producción
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_fixed_cost BOOLEAN DEFAULT FALSE, -- Fijo (preparación) vs Variable
    is_material BOOLEAN DEFAULT FALSE,   -- Material vs Mano de obra
    sort_order INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE
);

-- Configuración de Laminados / Barnices
CREATE TABLE laminates (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,         -- ej: "Plastificado Mate", "Barniz UV"
    billing_unit VARCHAR(50) NOT NULL,  -- 'per_sqm' | 'per_form'
    price DECIMAL(10,2) NOT NULL,
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE
);
```

### 3.2 Tablas de Clientes y Cotizaciones

```sql
-- Clientes
CREATE TABLE clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    company VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    address TEXT,
    notes TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Cabecera de Cotización
CREATE TABLE quotes (
    id SERIAL PRIMARY KEY,
    quote_number VARCHAR(20) UNIQUE NOT NULL,  -- Número consecutivo
    client_id INT REFERENCES clients(id),
    reference VARCHAR(255),                    -- Nombre del trabajo
    status VARCHAR(20) DEFAULT 'draft',        -- draft | sent | approved | rejected
    notes TEXT,
    utility_percentage DECIMAL(5,2) DEFAULT 0, -- % de utilidad global
    commission_percentage DECIMAL(5,2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Renglones de Cotización (hasta 6 cantidades)
CREATE TABLE quote_items (
    id SERIAL PRIMARY KEY,
    quote_id INT REFERENCES quotes(id) ON DELETE CASCADE,
    quantity INT NOT NULL,                     -- Cantidad de ejemplares
    press_id INT REFERENCES presses(id),
    paper_id INT REFERENCES papers(id),
    ink_id INT REFERENCES inks(id),
    product_type_id INT REFERENCES product_types(id),
    laminate_id INT REFERENCES laminates(id),
    -- Especificaciones del trabajo
    pages INT NOT NULL,
    width_cm DECIMAL(6,2) NOT NULL,
    height_cm DECIMAL(6,2) NOT NULL,
    colors_front INT NOT NULL DEFAULT 4,
    colors_back INT NOT NULL DEFAULT 0,
    -- Resultados del cálculo
    units_per_sheet INT,                       -- Cabida
    sheets_needed INT,
    waste_sheets INT,
    total_sheets INT,
    -- Costos calculados (JSON para flexibilidad)
    cost_breakdown JSONB,                      -- Desglose detallado de costos
    subtotal DECIMAL(12,2),
    total DECIMAL(12,2),
    unit_price DECIMAL(12,4),
    -- Montaje elegido
    imposition_data JSONB,                     -- Datos del montaje seleccionado
    sort_order INT DEFAULT 0
);

-- Líneas de Costo Detalladas (para el informe)
CREATE TABLE quote_cost_lines (
    id SERIAL PRIMARY KEY,
    quote_item_id INT REFERENCES quote_items(id) ON DELETE CASCADE,
    formula VARCHAR(50),                       -- Código de fórmula LitoPlan
    name VARCHAR(255) NOT NULL,
    quantity DECIMAL(12,4),
    unit_price DECIMAL(12,4),
    total DECIMAL(12,2),
    is_fixed BOOLEAN DEFAULT FALSE,
    is_material BOOLEAN DEFAULT FALSE,
    sort_order INT DEFAULT 0
);
```

---

## 4. Motor de Cálculo Core (Python)

### 4.1 `imposicion.py` — Algoritmo de Montaje

El algoritmo central resuelve: **¿cuántos y cómo se distribuyen las piezas en el pliego?**

```
Entradas:
  - Tamaño del trabajo (ancho × alto en cm)
  - Tamaño del pliego disponible (ancho × alto en cm)
  - Número de páginas
  - Parámetros: pinza (2cm), medianil (0.6cm), guía de corte (1cm)

Salidas:
  - Lista de imposiciones posibles (cabida, orientación, eficiencia)
  - Imposición recomendada (máxima cabida)

Algoritmo:
  1. Calcular área imprimible = pliego - pinza - guías de orilla
  2. Para cada orientación (normal e invertida del trabajo):
     a. cols = floor((área_ancho + medianil) / (ancho_trabajo + medianil))
     b. rows = floor((área_alto + medianil) / (alto_trabajo + medianil))
     c. cabida = cols × rows
  3. Para tiro/retiro (si aplica):
     - misma cabida pero imprime ambas caras en un pase
  4. Devolver todas las opciones ordenadas por eficiencia
```

### 4.2 `calculadora.py` — Cálculo de Costos

```
Componentes a calcular:
  1. PAPEL
     - pliegos_brutos = ceil(cantidad / cabida)  
     - merma = max(150 × caras, pliegos_brutos × 0.10)
     - pliegos_total = pliegos_brutos + merma
     - costo_papel = pliegos_total × precio_por_pliego

  2. TINTA  
     - area_m2 = (ancho_pliego × alto_pliego) / 10000
     - tiros_totales = pliegos_total × (1 + bool(retiro))
     - consumo_kg = tiros_totales / 1000 × consumo_std × num_colores
     - costo_tinta = max(consumo_kg × precio_kg, minimo_tinta)

  3. PLANCHAS (Fijo)
     - num_planchas = colores_frente + colores_reverso (si no es tiro/retiro)
     - num_planchas = colores_frente (si es tiro/retiro)
     - costo_planchas = num_planchas × precio_plancha

  4. IMPRESIÓN (PRENSA)
     - tiros_totales = pliegos_total × entradas_prensa
     - Precio por millar O por hora según configuración
     - costo_impresion = (tiros_totales / 1000) × precio_por_millar

  5. ACABADOS (por tipo de producto)
     - Para cada acabado en product_finishings:
       * Calcular cantidad según billing_unit
       * Aplicar tarifa (con escalas si aplica)
       * Calcular costo con mínimo

  6. LAMINADO (si aplica)
     - area_m2 = área total de formas a laminar
     - costo_laminado = area_m2 × precio_m2

  TOTAL = suma de todos los componentes
  PRECIO = TOTAL × (1 + utilidad) × (1 + comisión)
```

### 4.3 `optimizador.py` — Selección Óptima

```
Para cada papel disponible en catálogo:
  1. Calcular imposición óptima (máxima cabida)
  2. Calcular costo total
  3. Ordenar por costo descendente

Devolver top-N opciones con:
  - Configuración completa
  - Costo total desglosado
  - Precio unitario
  - Indicador de "recomendado" (menor costo)
```

---

## 5. API REST (FastAPI)

### Endpoints Principales

| Método | Ruta | Descripción |
|--------|------|-------------|
| `POST` | `/api/v1/quotes/calculate` | Calcular cotización (sin guardar) |
| `POST` | `/api/v1/quotes/` | Crear y guardar cotización |
| `GET` | `/api/v1/quotes/` | Listar cotizaciones |
| `GET` | `/api/v1/quotes/{id}` | Obtener cotización |
| `PUT` | `/api/v1/quotes/{id}` | Actualizar cotización |
| `GET` | `/api/v1/quotes/{id}/pdf` | Exportar PDF |
| `GET` | `/api/v1/papers/` | Listar papeles |
| `POST` | `/api/v1/papers/` | Crear papel |
| `PUT` | `/api/v1/papers/{id}` | Actualizar papel |
| `DELETE` | `/api/v1/papers/{id}` | Eliminar/desactivar papel |
| `GET` | `/api/v1/presses/` | Listar prensas |
| `GET` | `/api/v1/products/` | Listar tipos de producto |
| `GET` | `/api/v1/clients/` | Listar clientes |
| `POST` | `/api/v1/clients/` | Crear cliente |

### Payload de Cálculo (`POST /api/v1/quotes/calculate`)

```json
{
  "client_id": 1,
  "reference": "Revista Mensual Enero",
  "quantities": [1000, 2000, 5000],
  "items": [
    {
      "product_type": "revista",
      "pages": 32,
      "width_cm": 21.0,
      "height_cm": 27.9,
      "colors_front": 4,
      "colors_back": 4,
      "paper_id": null,       // null = buscar óptimo automáticamente
      "laminate_id": 1,
      "waste_override": null  // null = usar fórmula automática
    }
  ],
  "utility_percentage": 30,
  "commission_percentage": 5
}
```

### Respuesta de Cálculo

```json
{
  "quantities": [1000, 2000, 5000],
  "options": [
    {
      "paper": {"id": 3, "name": "Couché 70x95 115gr"},
      "press": {"id": 1, "name": "Roland 700 72x102"},
      "imposition": {"units_per_sheet": 8, "cols": 4, "rows": 2, "is_tiro_retiro": true},
      "is_recommended": true,
      "quantities_breakdown": [
        {
          "quantity": 1000,
          "sheets_needed": 128,
          "waste_sheets": 150,
          "total_sheets": 278,
          "cost_lines": [
            {"name": "Papel Couché 70x95", "qty": 278, "unit": 2.387, "total": 663.29},
            {"name": "Tinta Policromía", "qty": 1.12, "unit": 320.0, "total": 358.40},
            {"name": "Planchas CMYK", "qty": 4, "unit": 300.0, "total": 1200.00},
            {"name": "Impresión", "qty": 0.278, "unit": 4500.0, "total": 1251.00},
            {"name": "Alce Revista", "qty": 1.0, "unit": 850.0, "total": 850.00}
          ],
          "subtotal": 4322.69,
          "total": 6209.47,
          "unit_price": 6.21
        }
      ]
    }
  ]
}
```

---

## 6. Frontend React

### Flujo de Pantallas

```
Lista de Cotizaciones (/) 
    └── Nueva Cotización (/quotes/new)
         ├── Paso 1: Cliente + Referencia
         ├── Paso 2: Especificaciones del trabajo (páginas, tamaño, colores, papel, acabados)
         ├── Paso 3: Cantidades (1-6)
         └── Paso 4: Resultados y opciones de montaje
              └── Ver/Exportar PDF
    
Configuración (/settings)
    ├── Papeles
    ├── Prensas
    ├── Tintas
    └── Productos/Acabados
    
Clientes (/clients)
```

### Componentes Clave

| Componente | Descripción |
|------------|-------------|
| `QuoteForm` | Formulario con tabs: Datos → Cantidades → Resultados |
| `ImpositionViewer` | Visualización gráfica del montaje en el pliego |
| `CostBreakdownTable` | Tabla de desglose de costos (como LitoPlan) |
| `OptionSelector` | Cards de opciones de papel/montaje para elegir |
| `PriceListEditor` | CRUD de listas de precios con tabla editable |

---

## 7. Diagramas de Arquitectura

### Flujo de Cálculo

```mermaid
flowchart TD
    A[Usuario llena formulario] --> B[POST /api/v1/quotes/calculate]
    B --> C{paper_id = null?}
    C -- Si --> D[optimizador.py: probar todos los papeles]
    C -- No --> E[Usar papel seleccionado]
    D --> F[imposicion.py: calcular cabida por papel]
    E --> F
    F --> G[calculadora.py: calcular costos]
    G --> H[Ordenar por costo total]
    H --> I[Devolver top-N opciones con desglose]
    I --> J[Frontend muestra opciones con ImpositionViewer]
    J --> K{Usuario elige opción}
    K --> L[POST /api/v1/quotes -- guardar]
```

### Arquitectura de Capas

```mermaid
flowchart LR
    subgraph Frontend React
        A[QuoteForm] --> B[API Client axios]
    end
    subgraph Backend FastAPI
        C[Routes] --> D[Schemas Pydantic]
        D --> E[core/optimizador.py]
        E --> F[core/imposicion.py]
        E --> G[core/calculadora.py]
        C --> H[SQLAlchemy ORM]
    end
    subgraph Database
        I[(PostgreSQL)]
    end
    B --> C
    H --> I
```

---

## 8. Simplificaciones vs LitoPlan Original

| Característica | LitoPlan | Litho MVP | Razón |
|---|---|---|---|
| Prensas | Múltiples configurables | Una prensa principal | Simplificación de negocio |
| Tintas | Texto/Fondo/Policromía | Un tipo genérico | Simplificación de cálculo |
| Películas/CTP | Módulo separado | Incluido en planchas | Tecnología moderna (CTP) |
| Unidades papel | Pliego/resma/kg/m² | Solo precio por pliego | Precio directo en catálogo |
| Merma | Configurable global | 150 min + 10% fijo | Regla de negocio específica |
| Cajas plegadizas | Módulo completo | No incluido | Fuera de alcance |
| Gran formato/Plotter | Módulo completo | No incluido | Fuera de alcance |
| Cantidad de cantidades | Hasta 3 | Hasta 6 | Mejora funcional |

---

## 9. Stack y Dependencias

### Backend
```
fastapi==0.109.0
uvicorn==0.27.0
sqlalchemy==2.0.25
alembic==1.13.1
psycopg2-binary==2.9.9
pydantic==2.5.3
python-dotenv==1.0.0
numpy==1.26.3          # Cálculos de optimización
reportlab==4.0.8       # Generación PDF
openpyxl==3.1.2        # Exportación Excel
pytest==7.4.4          # Tests
httpx==0.26.0          # Tests de API
```

### Frontend
```
react@18.x
typescript@5.x
axios@1.x
@mui/material@5.x      # UI Components
react-router-dom@6.x
react-hook-form@7.x   # Formularios
@tanstack/react-query  # Cache y estado servidor
recharts@2.x           # Gráficas (para visor de montaje)
jspdf@2.x              # PDF en cliente (alternativo)
```

---

## 10. Fases de Implementación

### Fase 1 — Base y Motor de Cálculo (MVP Core)
1. Esquema de base de datos completo + migraciones Alembic
2. Datos semilla (prensa, papel, tinta, productos básicos)
3. `core/imposicion.py` con tests unitarios
4. `core/calculadora.py` con tests unitarios
5. `core/optimizador.py` con tests unitarios
6. Validar resultados contra LitoPlan con casos de prueba reales

### Fase 2 — API REST
1. Endpoints de configuración (papeles, prensas, tintas, productos)
2. Endpoint de cálculo `/quotes/calculate`
3. Endpoint de guardado y consulta de cotizaciones
4. Endpoint de clientes

### Fase 3 — Frontend React
1. Layout base + routing
2. Formulario de cotización (multi-paso)
3. Visualización de resultados y opciones de montaje
4. Pantallas de gestión de listas de precios

### Fase 4 — Reportes y PDF
1. Generación de PDF de cotización con ReportLab
2. Exportación a Excel
3. Historial de cotizaciones con filtros

### Fase 5 — Docker y Despliegue
1. `docker-compose.yml` para desarrollo
2. Configuración para VPS Hetzner
3. Variables de entorno y seguridad

---

## 11. Casos de Prueba de Validación vs LitoPlan

Para validar la precisión del motor (objetivo: ±2%):

```
Caso 1: Volante simple
  - 4000 volantes, 21×28 cm, 4+0 colores
  - Papel: Couché 70×95 115gr
  - Cabida esperada: 8 por pliego
  - Pliegos: 500 + merma 150 = 650

Caso 2: Revista estándar
  - 1000 revistas, 21×27.9 cm, 32 páginas, 4+4 colores
  - Papel: Couché 57×87 115gr
  - Tiro/retiro: aplica
  - Cabida esperada: 4 por pliego (8 páginas por pliego)

Caso 3: Libro económico
  - 500 libros, 14×21 cm, 128 páginas, 1+1 colores
  - Papel: Bond 61×90 75gr
  - Sin laminado

Caso 4: Tarjeta de presentación
  - 2000 tarjetas, 9×5 cm, 4+0 colores
  - Papel: Couché 57×87 300gr
  - Cabida máxima
```

---

**Última actualización**: 2026-02-26  
**Estado**: Plan aprobado — pendiente implementación  
**Próximo paso**: Fase 1 — Base de datos y motor de cálculo
