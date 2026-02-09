# Backend Calculation Blueprint - Production Technical Details

**Fecha:** 2026-02-08
**Versión:** 1.0
**Propósito:** Blueprint detallado para implementar cálculos técnicos de producción en backend

---

## 📐 **Fórmulas de Cálculo Confirmadas**

### **1. CÁLCULO DE PLANCHAS**

```python
# FÓRMULA: Planchas = Número de Colores × Número de Caras

# Para portadas (siempre 4 páginas = 2 caras):
plates_cover = 4 colores × 2 caras = 8 planchas

# Para interiores:
# - Cada cara imprime 4 páginas (frente/vuelta)
# - Número de caras = páginas_totales / 4
# - Ejemplo: 32 páginas = 8 caras
plates_interior = 4 colores × (total_pages / 4) caras

# Ejemplo con 32 páginas:
# 32 páginas / 4 = 8 caras
# 4 colores × 8 caras = 32 planchas
```

**Implementación en código:**
```python
def calculate_plates(colors_config: str, total_pages: int, section: str) -> dict:
    """
    Calculate number of plates needed for printing
    
    Args:
        colors_config: Color configuration (e.g., "4/4", "4/0")
        total_pages: Total pages for the section
        section: "cover" or "interior"
    
    Returns:
        dict with plates_count, colors, and faces
    """
    # Extract colors per side (e.g., "4/4" -> 4 colors per side)
    colors_per_side = int(colors_config.split("/")[0])
    
    if section == "cover":
        # Cover always has 4 pages = 2 faces (front and back)
        faces = 2
    else:
        # Interior: each face prints 4 pages
        faces = total_pages // 4
    
    plates_count = colors_per_side * faces
    
    return {
        "plates_count": plates_count,
        "colors_per_side": colors_per_side,
        "faces": faces,
        "section": section
    }
```

---

### **2. CÁLCULO DE PLIEGOS (SIN MERMA Y CON MERMA)**

```python
# PASO 1: Calcular páginas por pliego
# machine_usable_area = 68cm × 98cm = 6,664 cm²
# page_area = final_width × final_height (ej: 21cm × 29.7cm = 623.7 cm²)
# pages_per_sheet = floor(machine_usable_area / page_area)

# PASO 2: Calcular pliegos a imprimir (sin merma)
# sheets_to_print = ceil((quantity × pages_per_copy) / pages_per_sheet)
# Ejemplo: ceil((2000 × 32) / 8) = ceil(64,000 / 8) = 8,000 pliegos

# PASO 3: Calcular pliegos a comprar (con merma de 10%)
# sheets_to_buy = ceil(sheets_to_print × 1.10)
# Ejemplo: ceil(8,000 × 1.10) = 8,800 pliegos
```

**Implementación en código:**
```python
def calculate_sheets(
    machine_width: float,      # cm (ej: 68)
    machine_height: float,    # cm (ej: 98)
    final_width: float,       # cm (ej: 21)
    final_height: float,      # cm (ej: 29.7)
    quantity: int,            # number of copies (ej: 2000)
    pages_per_copy: int,      # pages per copy (ej: 32)
    waste_percentage: float = 10.0
) -> dict:
    """
    Calculate sheets needed with and without waste
    """
    # Calculate areas
    machine_usable_area = machine_width * machine_height  # cm²
    page_area = final_width * final_height  # cm²
    
    if page_area == 0:
        raise ValueError("Page area cannot be zero")
    
    # Pages per sheet (how many pages fit in one sheet)
    pages_per_sheet = floor(machine_usable_area / page_area)
    
    if pages_per_sheet == 0:
        raise ValueError("Final size too large for machine")
    
    # Calculate layout efficiency
    layout_efficiency = (pages_per_sheet * page_area / machine_usable_area) * 100
    
    # Sheets to print (without waste)
    total_pages_to_print = quantity * pages_per_copy
    sheets_to_print = ceil(total_pages_to_print / pages_per_sheet)
    
    # Sheets to buy (with waste)
    waste_multiplier = 1 + (waste_percentage / 100)
    sheets_to_buy = ceil(sheets_to_print * waste_multiplier)
    
    return {
        "pages_per_sheet": pages_per_sheet,
        "layout_efficiency": layout_efficiency,
        "sheets_to_print": sheets_to_print,      # Without waste
        "sheets_to_buy": sheets_to_buy,          # With waste
        "waste_percentage": waste_percentage,
        "waste_sheets": sheets_to_buy - sheets_to_print
    }
```

---

### **3. CÁLCULO DE IMPRESIONES (AGRUPADAS EN MILLARES)**

```python
# FÓRMULA: Impresiones = Millares × Colores Totales

# PASO 1: Calcular millares
# thousands = ceil(sheets_to_print / 1000)
# Ejemplo: ceil(8,000 / 1000) = 8 millares

# PASO 2: Calcular colores totales
# colors_total = colores_frente + colores_vuelta
# Ejemplo: 4/4 = 4 + 4 = 8 colores

# PASO 3: Calcular impresiones totales
# impressions = thousands × colors_total
# Ejemplo: 8 millares × 8 colores = 64 impresiones

# PASO 4: Calcular costo
# cost = impressions × cost_per_thousand_per_color
# Ejemplo: 64 × $250 = $16,000
```

**Implementación en código:**
```python
def calculate_impressions(
    sheets_to_print: int,      # sheets without waste (ej: 8000)
    colors_config: str,        # color configuration (ej: "4/4")
    cost_per_thousand: float = 250.0  # $250 per thousand per color
) -> dict:
    """
    Calculate printing impressions grouped in thousands
    """
    # Calculate thousands (round up)
    thousands = ceil(sheets_to_print / 1000)
    
    # Extract colors per side
    colors_front = int(colors_config.split("/")[0])
    colors_back = int(colors_config.split("/")[1])
    colors_total = colors_front + colors_back
    
    # Calculate impressions
    impressions_count = thousands * colors_total
    total_cost = impressions_count * cost_per_thousand
    
    return {
        "thousands": thousands,
        "colors_front": colors_front,
        "colors_back": colors_back,
        "colors_total": colors_total,
        "impressions_count": impressions_count,
        "cost_per_thousand": cost_per_thousand,
        "total_cost": total_cost
    }
```

---

### **4. CÁLCULO DE CAMBIOS (TIRO/RETIRO)**

```python
# Cada trabajo requiere 2 cambios: tiro y retiro
# Los pliegos se dividen equitativamente entre cambios

# PASO 1: Número de cambios (siempre 2)
changes = 2

# PASO 2: Pliegos por cambio
# sheets_per_change = sheets_to_print / changes
# Ejemplo: 8,000 / 2 = 4,000 pliegos por cambio
```

**Implementación en código:**
```python
def calculate_changes(sheets_to_print: int) -> dict:
    """
    Calculate change details (tiro/retiro)
    """
    changes = 2  # Always tiro and retiro
    sheets_per_change = sheets_to_print / changes
    
    return {
        "changes": changes,
        "sheets_per_change": sheets_per_change,
        "description": "Tiro y Retiro (2 cambios)"
    }
```

---

## 📊 **EJEMPLO COMPLETO DE CÁLCULO**

### **Trabajo:** 2,000 revistas de 32 páginas, tamaño carta (21×29.7cm)

```python
# DATOS DE ENTRADA
quantity = 2000
pages_per_copy = 32
final_width = 21.0  # cm
final_height = 29.7  # cm
colors_config = "4/4"
machine_width = 68.0  # cm
machine_height = 98.0  # cm

# 1. CÁLCULO DE PLIEGOS
sheet_calc = calculate_sheets(
    machine_width=68.0,
    machine_height=98.0,
    final_width=21.0,
    final_height=29.7,
    quantity=2000,
    pages_per_copy=32
)

# Resultado:
# {
#     "pages_per_sheet": 8,
#     "sheets_to_print": 8000,  # 2000 × 32 / 8
#     "sheets_to_buy": 8800,    # 8000 × 1.10
#     "waste_sheets": 800
# }

# 2. CÁLCULO DE PLANCHAS
plates_cover = calculate_plates("4/4", 4, "cover")
# Resultado: {"plates_count": 8, "colors_per_side": 4, "faces": 2}

plates_interior = calculate_plates("4/4", 32, "interior")
# Resultado: {"plates_count": 32, "colors_per_side": 4, "faces": 8}

# 3. CÁLCULO DE IMPRESIONES
impressions = calculate_impressions(8000, "4/4")
# Resultado:
# {
#     "thousands": 8,
#     "colors_total": 8,
#     "impressions_count": 64,  # 8 × 8
#     "total_cost": 16000.0     # 64 × $250
# }

# 4. CÁLCULO DE CAMBIOS
changes = calculate_changes(8000)
# Resultado:
# {
#     "changes": 2,
#     "sheets_per_change": 4000.0
# }
```

---

## 🗄️ **ESTRUCTURA DE METADATA PARA QUOTEITEM**

```python
# Estructura JSON para el campo metadata en QuoteItem

metadata = {
    # Planchas
    "plates_count": 32,                    # Total de planchas para esta sección
    "colors_per_side": 4,                  # Colores por cara (ej: 4)
    "faces": 8,                            # Número de caras (páginas/4)
    
    # Pliegos
    "sheets_to_print": 8000,               # Pliegos sin merma
    "sheets_to_buy": 8800,                 # Pliegos con merma (10%)
    "waste_sheets": 800,                   # Pliegos de merma
    "pages_per_sheet": 8,                  # Páginas que caben por pliego
    "layout_efficiency": 85.3,             # Eficiencia de layout (%)
    
    # Impresiones
    "thousands": 8,                        # Millares a imprimir
    "colors_total": 8,                     # Colores totales (4/4 = 8)
    "impressions_count": 64,               # Impresiones totales (millares)
    "cost_per_thousand": 250.0,            # Costo por millar por color
    
    # Cambios
    "changes": 2,                          # Número de cambios (tiro/retiro)
    "sheets_per_change": 4000.0,           # Pliegos por cambio
    
    # Papel
    "paper_size": "61×90cm",               # Medida de hoja
    "paper_grammage": 130,                 # Gramaje (g/m²)
    "paper_type": "Couche Brillante",      # Tipo de papel
    "total_weight_kg": 450.5,              # Peso total en kg
    
    # Acabados
    "finishing_type": "Laminado Mate",     # Tipo de acabado
    "finishing_coverage": "full",          # Cobertura (full/spot)
    
    # Encuadernación
    "binding_type": "Engrapado",           # Tipo de encuadernación
    "binding_copies": 2000,                # Número de copias
    
    # Sección
    "section": "interior"                  # 'cover' o 'interior'
}
```

---

## 🔧 **MÉTODO PRINCIPAL: calculate_production_details()**

```python
def calculate_production_details(
    self,
    quote: Quote,
    machine: Machine,
    cover_paper: Paper,
    interior_paper: Paper,
    cover_finishings: List[Finishing],
    interior_finishings: List[Finishing],
    binding_type: str
) -> dict:
    """
    Calculate complete production details for a quote
    
    Returns:
        dict with all technical details organized by section
    """
    
    # 1. Calculate sheet layout
    sheet_layout = self.calculate_sheets(
        machine_width=machine.usable_width,
        machine_height=machine.usable_height,
        final_width=quote.final_width,
        final_height=quote.final_height,
        quantity=quote.quantity,
        pages_per_copy=quote.pages
    )
    
    # 2. Calculate plates for cover and interior
    plates_cover = self.calculate_plates(
        colors_config=quote.colors,
        total_pages=4,  # Cover always has 4 pages
        section="cover"
    )
    
    plates_interior = self.calculate_plates(
        colors_config=quote.colors,
        total_pages=quote.pages,
        section="interior"
    )
    
    # 3. Calculate impressions
    impressions = self.calculate_impressions(
        sheets_to_print=sheet_layout["sheets_to_print"],
        colors_config=quote.colors
    )
    
    # 4. Calculate changes
    changes = self.calculate_changes(
        sheets_to_print=sheet_layout["sheets_to_print"]
    )
    
    # 5. Calculate paper costs
    cover_paper_cost = self._calculate_paper_cost(
        sheets=sheet_layout["sheets_to_buy"],  # Use same sheets for cover
        paper=cover_paper
    )
    
    interior_paper_cost = self._calculate_paper_cost(
        sheets=sheet_layout["sheets_to_buy"],  # Use same sheets for interior
        paper=interior_paper
    )
    
    # 6. Calculate finishing costs
    cover_finishing_cost = self._calculate_finishing_cost(
        finishings=cover_finishings,
        sheets=sheet_layout["sheets_to_print"]
    )
    
    interior_finishing_cost = self._calculate_finishing_cost(
        finishings=interior_finishings,
        sheets=sheet_layout["sheets_to_print"]
    )
    
    # 7. Calculate binding cost
    binding_cost = self._calculate_binding_cost(
        binding_type=binding_type,
        quantity=quote.quantity
    )
    
    # 8. Compile results
    return {
        "sheet_layout": sheet_layout,
        "plates": {
            "cover": plates_cover,
            "interior": plates_interior,
            "total": plates_cover["plates_count"] + plates_interior["plates_count"]
        },
        "impressions": impressions,
        "changes": changes,
        "paper": {
            "cover": {
                "paper": cover_paper,
                "cost": cover_paper_cost,
                "sheets": sheet_layout["sheets_to_buy"]
            },
            "interior": {
                "paper": interior_paper,
                "cost": interior_paper_cost,
                "sheets": sheet_layout["sheets_to_buy"]
            }
        },
        "finishings": {
            "cover": cover_finishing_cost,
            "interior": interior_finishing_cost
        },
        "binding": {
            "type": binding_type,
            "cost": binding_cost,
            "quantity": quote.quantity
        }
    }
```

---

## 🧪 **TESTS DE VALIDACIÓN**

```python
def test_calculate_plates():
    # Test cover (4 pages)
    result = calculate_plates("4/4", 4, "cover")
    assert result["plates_count"] == 8  # 4 colors × 2 faces
    assert result["faces"] == 2
    
    # Test interior (32 pages)
    result = calculate_plates("4/4", 32, "interior")
    assert result["plates_count"] == 32  # 4 colors × 8 faces
    assert result["faces"] == 8

def test_calculate_sheets():
    # Test with 2000 copies, 32 pages, letter size
    result = calculate_sheets(68, 98, 21, 29.7, 2000, 32)
    assert result["pages_per_sheet"] == 8
    assert result["sheets_to_print"] == 8000
    assert result["sheets_to_buy"] == 8800  # 8000 × 1.10
    assert result["waste_sheets"] == 800

def test_calculate_impressions():
    # Test with 8000 sheets, 4/4 colors
    result = calculate_impressions(8000, "4/4")
    assert result["thousands"] == 8
    assert result["colors_total"] == 8
    assert result["impressions_count"] == 64  # 8 × 8
    assert result["total_cost"] == 16000.0  # 64 × $250

def test_calculate_changes():
    result = calculate_changes(8000)
    assert result["changes"] == 2
    assert result["sheets_per_change"] == 4000.0
```

---

## 📋 **CHECKLIST DE IMPLEMENTACIÓN**

### **Backend - CalculationService**
- [ ] Implementar `calculate_plates()`
- [ ] Implementar `calculate_sheets()`
- [ ] Implementar `calculate_impressions()`
- [ ] Implementar `calculate_changes()`
- [ ] Implementar `calculate_production_details()` (método principal)
- [ ] Actualizar `_calculate_paper_cost()` para incluir metadata
- [ ] Actualizar `_calculate_finishing_cost()` para incluir metadata
- [ ] Actualizar `_calculate_binding_cost()` para incluir metadata

### **Backend - Models**
- [ ] Verificar que QuoteItem.metadata sea tipo TEXT/JSON
- [ ] Asegurar que metadata puede almacenar estructura completa

### **Backend - API Endpoints**
- [ ] Modificar `POST /quotes/paginated` para llamar `calculate_production_details()`
- [ ] Guardar metadata en cada QuoteItem creado
- [ ] Devolver datos técnicos en la respuesta

### **Tests**
- [ ] Crear tests para cada método de cálculo
- [ ] Validar cálculos con ejemplos conocidos
- [ ] Test de integración con quote completo

---

## 📝 **NOTAS DE IMPLEMENTACIÓN**

### **Consideraciones Importantes:**

1. **Redondeo**: Usar `ceil()` para pliegos e impresiones (no se puede imprimir medio pliego)
2. **Eficiencia**: Calcular y guardar layout_efficiency para análisis
3. **Metadata**: Guardar TODOS los datos técnicos en QuoteItem.metadata como JSON
4. **Separación**: Calcular portadas e interiores por separado si usan papeles diferentes
5. **Cambios**: Siempre son 2 (tiro/retiro), dividir pliegos equitativamente

### **Constantes a Definir:**
```python
MACHINE_USABLE_WIDTH = 68.0  # cm
MACHINE_USABLE_HEIGHT = 98.0  # cm
WASTE_PERCENTAGE = 10.0  # 10% merma de papel
PLATE_COST = 300.0  # Costo por plancha
PRINTING_COST_PER_THOUSAND = 250.0  # Costo por millar por color
CHANGES_PER_JOB = 2  # Tiro y retiro
```

### **Formato de Respuesta API:**
```json
{
  "quote_id": 1248,
  "production_details": {
    "sheet_layout": {
      "pages_per_sheet": 8,
      "sheets_to_print": 8000,
      "sheets_to_buy": 8800,
      "waste_percentage": 10
    },
    "plates": {
      "cover": {"plates_count": 8, "colors_per_side": 4, "faces": 2},
      "interior": {"plates_count": 32, "colors_per_side": 4, "faces": 8},
      "total": 40
    },
    "impressions": {
      "thousands": 8,
      "colors_total": 8,
      "impressions_count": 64,
      "total_cost": 16000.0
    },
    "changes": {
      "changes": 2,
      "sheets_per_change": 4000.0
    }
  }
}
```

---

**Blueprint completo para implementación del backend. Listo para desarrollo en modo Code.**
