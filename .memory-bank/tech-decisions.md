# Decisiones Técnicas del Proyecto

## 🏗️ Arquitectura General

### **Patrón: API REST + Biblioteca de Cálculo**
**Decisión**: Crear una API REST con FastAPI que exponga endpoints de cotización, y una biblioteca Python independiente para los cálculos complejos.

**Justificación**:
- **API REST**: Permite integración con ERP existente (React + FastAPI + PostgreSQL)
- **Biblioteca independiente**: Los cálculos pueden usarse sin la API (testing, scripts, integraciones futuras)
- **Separación de responsabilidades**: Lógica de negocio separada de la capa de presentación

**Implementación**:
```
/cotizador/
├── core/                    # Biblioteca de cálculos
│   ├── __init__.py
│   ├── imposicion.py       # Algoritmos de montaje
│   ├── calculadora.py      # Cálculo de costos
│   └── optimizador.py      # Optimización de combinaciones
├── api/                     # API REST
│   ├── main.py
│   ├── routes/
│   └── models/
├── database/               # Modelos y conexión DB
└── frontend/               # React App
```

## 🛠️ Stack Tecnológico

### **Backend: Python + FastAPI**
**Decisión**: Usar Python 3.11+ con FastAPI para el backend.

**Justificación**:
- **Compatibilidad**: Mismo stack que el ERP existente
- **Rendimiento**: FastAPI es rápido y moderno
- **Tipado**: Soporte para type hints y validación automática
- **Async**: Soporte para operaciones asíncronas

**Dependencias clave**:
- `fastapi`: Framework web
- `sqlalchemy`: ORM para PostgreSQL
- `pydantic`: Validación de datos
- `numpy`: Cálculos numéricos para optimización

### **Frontend: React + TypeScript**
**Decisión**: React con TypeScript para la interfaz de usuario.

**Justificación**:
- **Consistencia**: Mismo stack que el ERP existente
- **Tipado estático**: Reduce errores en desarrollo
- **Componentes reutilizables**: Facilita mantenimiento
- **Ecosistema**: Amplia disponibilidad de librerías

**Dependencias clave**:
- `react`: Librería UI
- `typescript`: Tipado estático
- `axios`: Cliente HTTP para la API
- `mui/material`: Componentes UI

### **Base de Datos: PostgreSQL**
**Decisión**: PostgreSQL 14+ para almacenamiento de datos.

**Justificación**:
- **Compatibilidad**: Misma base de datos que el ERP
- **Rendimiento**: Buen manejo de datos numéricos y cálculos
- **JSON**: Soporte para campos JSON para configuraciones flexibles
- **Confiabilidad**: ACID compliance para datos financieros

## 📐 Modelo de Datos

### **Simplificaciones vs LitoPlan**

| Componente | LitoPlan | Nuestro Sistema | Razón |
|------------|----------|-----------------|--------|
| **Prensas** | Múltiples máquinas | Una sola prensa | Simplificación de negocio |
| **Tintas** | Texto, Fondo, Policromía | Un solo tipo | Simplificación de cálculo |
| **Unidades de Papel** | Pliego, resma, kg, m² | Solo pliego | Precio directo por pliego |
| **Merma** | Configurable por máquina | 150 pliegos/cara + 10% | Regla de negocio específica |
| **Productos** | 15+ tipos | 5 tipos (libros, revistas, catálogos, volantes, flyers) | Enfoque en productos principales |

### **Entidades Principales**

```sql
-- Papeles (convertidos de precio por millar a precio por pliego)
CREATE TABLE papers (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100),  -- 'bond', 'couché', 'cartulina'
    weight_gsm INTEGER,   -- gramaje
    width_cm DECIMAL(5,2), -- ancho del pliego
    height_cm DECIMAL(5,2), -- alto del pliego
    price_per_thousand DECIMAL(10,2), -- precio por millar
    price_per_sheet DECIMAL(10,4), -- calculado: price_per_thousand / 1000
    created_at TIMESTAMP DEFAULT NOW()
);

-- Prensa (configuración única)
CREATE TABLE press_config (
    id SERIAL PRIMARY KEY,
    max_paper_width_cm DECIMAL(5,2), -- 72 cm
    max_paper_height_cm DECIMAL(5,2), -- 102 cm
    print_area_width_cm DECIMAL(5,2), -- 68 cm
    print_area_height_cm DECIMAL(5,2), -- 98 cm
    gripper_margin_cm DECIMAL(4,2), -- 2 cm
    created_at TIMESTAMP DEFAULT NOW()
);

-- Productos (libros, revistas, catálogos, volantes, flyers)
CREATE TABLE products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL, -- 'Libro', 'Revista', 'Catálogo', 'Volante', 'Flyer'
    description TEXT,
    bindings JSONB, -- ['alce', 'pliegue', 'corte', 'costura', 'refile']
    created_at TIMESTAMP DEFAULT NOW()
);

-- Acabados (operaciones de terminado)
CREATE TABLE finishes (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL, -- 'Alce', 'Pliegue', 'Corte', 'Costura'
    product_id INTEGER REFERENCES products(id),
    calculation_type VARCHAR(50), -- 'per_thousand', 'per_unit', 'per_hour'
    price DECIMAL(10,2),
    standard_per_hour DECIMAL(8,2), -- para cálculo por hora
    minimum_charge DECIMAL(10,2),
    created_at TIMESTAMP DEFAULT NOW()
);

-- Cotizaciones
CREATE TABLE quotes (
    id SERIAL PRIMARY KEY,
    quote_number VARCHAR(50) UNIQUE,
    client_name VARCHAR(255),
    product_id INTEGER REFERENCES products(id),
    quantity INTEGER,
    pages INTEGER,
    colors INTEGER,
    width_cm DECIMAL(5,2),
    height_cm DECIMAL(5,2),
    paper_id INTEGER REFERENCES papers(id),
    use_retiro BOOLEAN DEFAULT FALSE,
    waste_percentage DECIMAL(5,2) DEFAULT 10.0,
    waste_minimum INTEGER DEFAULT 150,
    calculations JSONB, -- resultados del cálculo
    total_cost DECIMAL(12,2),
    unit_cost DECIMAL(12,2),
    created_at TIMESTAMP DEFAULT NOW(),
    created_by INTEGER
);
```

## 🧮 Algoritmos de Cálculo

### **Cálculo de Merma (Waste)**
**Regla de negocio**: `merma = máximo(150 pliegos/cara × número de caras, total_pliegos × 0.10)`

```python
def calcular_merma(total_pliegos: int, imprime_ambas_caras: bool) -> dict:
    """
    Calcula la merma según reglas específicas del negocio.
    
    Args:
        total_pliegos: Pliegos totales necesarios
        imprime_ambas_caras: True si se imprime por ambos lados
    
    Returns:
        Dict con pliegos de merma por cara y totales
    """
    MINIMO_POR_CARA = 150
    PORCENTAJE_MERMA = 0.10
    
    num_caras = 2 if imprime_ambas_caras else 1
    
    # Calcular merma por porcentaje
    merma_porcentaje = total_pliegos * PORCENTAJE_MERMA
    
    # Calcular merma mínima
    merma_minima = MINIMO_POR_CARA * num_caras
    
    # Usar el mayor valor
    merma_total = max(merma_porcentaje, merma_minima)
    
    # Distribuir por cara
    merma_por_cara = merma_total / num_caras
    
    return {
        'merma_total': ceil(merma_total),
        'merma_por_cara': ceil(merma_por_cara),
        'num_caras': num_caras,
        'metodo': 'porcentaje' if merma_porcentaje > merma_minima else 'minimo'
    }
```

### **Cálculo de Imposición (Montaje)**
**Consideraciones**:
- Medianiles: 6 mm (0.6 cm) entre páginas
- Guías de corte: 1 cm para información
- Pinza: 2 cm en un borde
- Área útil: (ancho_pliego - pinza) × (alto_pliego - guias)

```python
def calcular_imposicion(ancho_pagina: float, alto_pagina: float,
                       ancho_pliego: float, alto_pliego: float,
                       gripper_margin: float = 2.0) -> dict:
    """
    Calcula la disposición óptima de páginas en un pliego.
    
    Args:
        ancho_pagina, alto_pagina: Dimensiones de la página final
        ancho_pliego, alto_pliego: Dimensiones del pliego
        gripper_margin: Margen de pinza (default 2 cm)
    """
    MEDIANIL = 0.6  # 6 mm
    GUIAS_CORTE = 1.0  # 1 cm
    
    # Área útil (restando pinza y guías)
    area_util_ancho = ancho_pliego - gripper_margin
    area_util_alto = alto_pliego - GUIAS_CORTE
    
    # Calcular cabida en ambas orientaciones
    cabida_h = calcular_cabida_exacta(
        ancho_pagina, alto_pagina,
        area_util_ancho, area_util_alto,
        MEDIANIL
    )
    
    cabida_v = calcular_cabida_exacta(
        alto_pagina, ancho_pagina,
        area_util_ancho, area_util_alto,
        MEDIANIL
    )
    
    # Seleccionar mejor cabida
    if cabida_h['total'] >= cabida_v['total']:
        return cabida_h
    else:
        return cabida_v
```

## 🔄 Estrategia de Implementación

### **Fase 1: MVP Local**
**Objetivo**: Funcionalidad básica en entorno local

**Componentes**:
1. **Base de datos**: Esquema PostgreSQL
2. **API básica**: Endpoint POST `/api/v1/quotes/calculate`
3. **Biblioteca de cálculo**: Funciones de imposición y costos
4. **Frontend simple**: Formulario para probar cálculos

**Criterios de éxito**:
- Cálculo correcto para cotización simple (libro 1000 ejemplares, 100 páginas)
- Validación de resultados contra LitoPlan (±5%)

### **Fase 2: Funcionalidades Completas**
**Objetivo**: Replicar funcionalidades clave de LitoPlan

**Componentes**:
1. **Optimización**: Selección automática de mejor tamaño de pliego
2. **Tiro/Retiro**: Implementación completa con validaciones
3. **Múltiples cantidades**: Hasta 6 cantidades por cotización
4. **Acabados**: Configuración por producto
5. **Reportes**: Exportación de resultados

**Criterios de éxito**:
- Todos los tipos de productos funcionando
- Optimización de pliego seleccionando automáticamente el más eficiente

### **Fase 3: Integración Cloud**
**Objetivo**: Integración con ERP en VPS Hetzner

**Componentes**:
1. **Autenticación**: JWT o API keys
2. **Multi-usuario**: Roles y permisos
3. **Historial**: Almacenamiento de cotizaciones
4. **API para ERP**: Endpoints para integración

**Criterios de éxito**:
- ERP puede consumir API para cotizaciones
- Rendimiento <2 segundos por cotización

## 📊 Validación y Testing

### **Estrategia de Testing**
1. **Unit tests**: Funciones de cálculo individual
2. **Integration tests**: Flujo completo de cotización
3. **Regression tests**: Comparación con LitoPlan legacy
4. **Edge cases**: Trabajos con dimensiones especiales

### **Casos de Prueba Clave**
- Libro 1000 ejemplares, 200 páginas, 4 colores
- Revista 5000 ejemplares, 50 páginas, 4 colores
- Volante 10000 ejemplares, 2 páginas, 4 colores
- Flyer 5000 ejemplares, 1 página, 1 color

---

**Última actualización**: 2026-02-09
**Versión**: 1.0
**Estado**: Decisiones técnicas documentadas