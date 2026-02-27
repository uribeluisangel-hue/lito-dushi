# Especificación - Tipos de Productos y Materiales

## Fecha: 2026-02-27

## Objetivo
Definir los tipos de productos del sistema Litho, distinguiendo entre impresos paginados y no paginados, con sus respectivos papeles, acabados y encuadernaciones.

---

## 1. Categorías Principales

### 1.1 Impresos NO PAGINADOS
Productos de una sola página o cara doble, sin encuadernación.

| Producto | Descripción | Paginas | Encuadernación |
|----------|-------------|---------|----------------|
| Volante | Una página, simple o doble cara | 1 | Ninguna |
| Flyer Doble | Folleto doblado | 1-2 | Dobllez |
| Tarjeta | Tarjetas de presentación | 1 | Ninguna |
| Poster | Cartel grande | 1 | Ninguna |

**Materiales:** 
- Solo un tipo de papel por trabajo
- No hay区分 entre interiores y portada

### 1.2 Impresos PAGINADOS
Productos con múltiples páginas que requieren encuadernación.

| Producto | Descripción | Páginas | Encuadernación |
|----------|-------------|---------|----------------|
| Revista | Publicación grapada | 8-64 | Grapa |
| Libro | Libro cosido/encolado | 32+ | Cosido/Fresado |
| Catálogo | Catálogo de productos | 16-100 | Grapa/Cosido |
| Folleto | Brochure multipágina | 4-24 | Grapa |

**Materiales:**
- **Interiores**: Hasta 3 tipos de papel diferentes (ej: papel económico + papel premium)
- **Portada**: Un tipo de papel diferente (generalmente más grueso)

---

## 2. Estructura de Datos para Impresos Paginados

### 2.1 Modelo de Cotización (QuoteItem)

```python
class QuoteItemRequest(BaseModel):
    # Identificación
    product_type_id: int
    
    # Dimensiones
    width_cm: float
    height_cm: float  # Tamaño final (ej: carta, tabloide)
    
    # Cantidad
    quantity: int
    
    # Impresión
    colors_front: int = 4  # Colores frente
    colors_back: int = 4   # Colores reverso
    
    # Paginación
    pages: int = 1          # Total de páginas
    
    # Sección de INTERIORES (para paginados)
    interior_sections: List[InteriorSection] = []
    
    # Sección de PORTADA
    cover_paper_id: Optional[int] = None
    cover_colors_front: int = 4
    cover_colors_back: int = 0
    
    # Acabados y laminado
    has_finishings: bool = False
    has_laminate: bool = False
    laminate_id: Optional[int] = None
```

### 2.2 Modelo de Sección de Interiores

```python
class InteriorSection(BaseModel):
    """Una sección de interiores con su propio papel e impresión"""
    name: str                    # "Sección 1", "Interiores", etc.
    pages: int                   # Cantidad de páginas en esta sección
    paper_id: int                # Tipo de papel para esta sección
    colors_front: int = 4        # Colores frente
    colors_back: int = 4         # Colores reverso
    
    # Cálculos independientes para cada sección
    # - Imposición propia
    # - Costo de planchas propio
    # - Costo de impresión propio
```

### 2.3 Ejemplo: Revista de 32 páginas

```
REVISTA 32 PÁGINAS (16 hojas)
├── PORTADA (2 páginas = 1 hoja)
│   ├── Papel: Couche Brillante 250g
│   ├── Impresión: 4+4 colores
│   └── Laminado: Brillo
│
├── INTERIORES - Sección 1 (16 páginas = 8 hojas)
│   ├── Papel: Bond Discovery 90g
│   ├── Impresión: 4+4 colores
│   └── Gramaje: 90g
│
└── INTERIORES - Sección 2 (14 páginas = 7 hojas)
    ├── Papel: Papel Periodístico
    ├── Impresión: 1+1 color (negro)
    └── Gramaje: 57g
```

---

## 3. Papeles por Tipo de Producto

### 3.1 Impresos NO PAGINADOS

| Producto | Papel Recomendado | Gramaje |
|----------|-------------------|---------|
| Volante | Couche Brillante/Mate | 115g, 150g |
| Flyer Doble | Couche Brillante/Mate | 115g, 150g |
| Tarjeta | SBS, Bond, Opalina | 200g, 300g, 400g |
| Poster | Couche, Bond | 115g, 150g |

### 3.2 Impresos PAGINADOS - Portadas

| Producto | Papel Recomendado | Gramaje |
|----------|-------------------|---------|
| Revista | Couche Brillante | 150g, 200g, 250g |
| Libro | Couche, SBS | 150g, 200g, 250g |
| Catálogo | Couche Brillante | 150g, 200g, 250g |
| Folleto | Couche | 115g, 150g |

### 3.3 Impresos PAGINADOS - Interiores

| Sección | Papel Recomendado | Gramaje |
|---------|-------------------|---------|
| Económica | Bond, Periodístico | 57g, 75g, 90g |
| Estándar | Bond Discovery | 75g, 90g |
| Premium | Couche Mate | 90g, 115g |

---

## 4. Acabados (Finishings)

### 4.1 Acabados Disponibles

| Acabado | Descripción | Aplicable a |
|---------|-------------|-------------|
| Suaje | Corte con forma | Tarjetas, Volantes |
| Medio Corte | Prefaldado para doblado | Flyers, Folletos |
| Barniz UV | Brillo selectivo | Revistas, Catálogos |
| Lacre | Sellado decorativo | Invitaciones |
| Perforado | Agujeros parabinder | Manuales |

### 4.2 Tipos de Encuadernación

| Encuadernación | Descripción | Páginas |
|----------------|-------------|---------|
| Grapa | Grapa en lomo | 4-64 |
| Cosido | Hilo en lomo | 32-500 |
| Fresado | Encolado de lomo | 48-300 |
| Espiral | Binding spiral | 20-200 |
| Canutillo | Canutillo plástico | 20-200 |

---

## 5. Cambios Requeridos en el Backend

### 5.1 Nuevos Modelos

1. **InteriorSection** - Para定义了 secciones de interiores
2. **CoverConfig** - Configuración de portada
3. **BindingType** - Tipos de encuadernación
4. **FinishingType** - Tipos de acabado

### 5.2 Actualizar QuoteItem

```python
# Nuevo esquema para items de cotización paginada
class PaginatedQuoteItem(BaseModel):
    """Item de cotización para impresos paginados"""
    product_type_id: int
    quantity: int
    
    # Tamaño final
    width_cm: float
    height_cm: float
    
    # Portada
    cover_paper_id: int
    cover_colors_front: int = 4
    cover_colors_back: int = 0
    
    # Interiores (hasta 3 secciones)
    interior_sections: List[InteriorSection]
    
    # Encuadernación
    binding_type: str  # "grapa", "cosido", "fresado", "espiral"
    
    # Acabados
    finishings: List[int] = []
    laminate_id: Optional[int] = None
```

### 5.3 Actualizar Motor de Cálculo

Para impresos paginados:
1. Calcular cada sección de interiores por separado
2. Calcular portada independientemente
3. Sumar costos de todas las secciones
4. Agregar costo de encuadernación
5. Aplicar acabados y laminado

---

## 6.API Endpoints Necesarios

### 6.1 Endpoints Existentes (ya funcionando)
- `GET /api/v1/products/` - Tipos de productos
- `GET /api/v1/papers/` - Catálogo de papeles
- `GET /api/v1/presses/` - Prensas
- `GET /api/v1/laminates/` - Laminados

### 6.2 Endpoints por Crear
- `GET /api/v1/bindings/` - Tipos de encuadernación
- `GET /api/v1/finishings/` - Tipos de acabados
- `POST /api/v1/quotes/calculate-paginated` - Calcular cotización paginada
- `GET /api/v1/papers/adhesives` - Solo papeles adhesivos
- `GET /api/v1/papers/print` - Solo papeles de impresión

---

## 7. Pendiente para Próxima Sesión

1. [ ] Crear endpoint para tipos de encuadernación
2. [ ] Crear endpoint para tipos de acabados
3. [ ] Implementar cálculo para impresos paginados
4. [ ] Actualizar frontend para manejar ambos tipos de productos
5. [ ] Agregar papers de impresos paginados (bond, periodístico)
6. [ ] Definir acabados adicionales en base de datos
