# Lógica de Cálculo Confirmada — Motor de Cotización Litho

> Documento con las reglas de negocio validadas directamente con el usuario.
> Fuente: conversación 2026-02-26. Prensa: Heidelberg Speedmaster.

---

## 1. Conceptos Clave de Impresión Offset

| Término | Definición |
|---------|-----------|
| **Pliego** | Hoja de papel que entra a la prensa (ej: 61×90, 70×95, 72×102 cm) |
| **Plancha** | Lámina de aluminio 710×1100 mm. **1 plancha por color**. Se usa para imprimir todos los pliegos del tiraje |
| **Forma** | Juego único de planchas para un contenido diferente (ej: páginas 1–16 vs 17–32) |
| **Cabida** | Número de páginas/piezas que caben en **una cara** del pliego |
| **Tiro** | Primera pasada de impresión (frente del pliego) |
| **Retiro** | Segunda pasada (vuelta del pliego). Mismo pliego, otro lado |
| **Vuelta de Bandera** | Técnica work-and-turn: se usan las **mismas planchas** para imprimir frente y vuelta girando el pliego |

---

## 2. Tipos de Producto y su Unidad de Imposición

| Producto | Unidad de cabida | Tipo de planchas |
|---------|-----------------|------------------|
| Volante / Flyer | Pieza final (tamaño terminado) | 1 forma, tiro solo o tiro/retiro |
| Tarjeta | Pieza final | 1 forma, tiro solo |
| Revista / Catálogo (interiores) | **Página individual** | N formas, tiro y retiro regular |
| Revista / Catálogo (portada) | Pieza abierta (portada+contraportada) | 1 forma, **vuelta de bandera** |
| Libro (interiores) | **Página individual** | N formas, tiro y retiro regular |

---

## 3. Cálculo de Imposición (Cabida)

```python
def calcular_cabida(
    piece_w: float,   # ancho terminado de la pieza/página (cm)
    piece_h: float,   # alto terminado de la pieza/página (cm)
    print_w: float,   # ancho imprimible de la prensa (cm)
    print_h: float,   # alto imprimible de la prensa (cm)
    gutter: float,    # medianil entre piezas (0.6 cm)
) -> tuple[int, str]:
    """Devuelve (cabida, orientacion) para la orientación óptima."""

    # Orientación normal
    cols_n = int((print_w + gutter) / (piece_w + gutter))
    rows_n = int((print_h + gutter) / (piece_h + gutter))
    cabida_n = cols_n * rows_n

    # Orientación rotada 90°
    cols_r = int((print_w + gutter) / (piece_h + gutter))
    rows_r = int((print_h + gutter) / (piece_w + gutter))
    cabida_r = cols_r * rows_r

    if cabida_n >= cabida_r:
        return cabida_n, "normal"
    else:
        return cabida_r, "rotada"
```

**Parámetros de la prensa Heidelberg Speedmaster (configuración base):**
- Máximo papel: 72×102 cm
- Área imprimible: 68×98 cm
- Pinza: ya incluida en el área imprimible (la prensa la descuenta internamente)
- Medianil: 0.6 cm

**Ejemplo — Página carta (21.6×27.9 cm) en pliego 61×90:**
```
print_w = 59, print_h = 88  (aprox para 61×90)
Normal:
  cols = floor((59 + 0.6) / (21.6 + 0.6)) = floor(59.6 / 22.2) = 2
  rows = floor((88 + 0.6) / (27.9 + 0.6)) = floor(88.6 / 28.5) = 3
  cabida = 6 páginas por cara

  ← PERO el usuario confirmó 8 páginas por cara con 61×90 en carta.
  Esto sugiere que las medidas reales del área imprimible se deben verificar
  con la prensa real y calibrar el parámetro print_w/print_h.
```

> ⚠️ **Acción requerida**: Confirmar las dimensiones exactas del área imprimible
> de la prensa para cada tamaño de pliego. El algoritmo es correcto;
> los parámetros necesitan calibración con la máquina real.

---

## 4. Cálculo de Formas (Juegos de Planchas Únicos)

```python
from math import ceil

def calcular_num_formas(
    total_pages: int,          # Total de páginas del producto (ej: 32)
    pages_per_sheet: int,      # Páginas por pliego completo (tiro + retiro)
) -> int:
    """
    Número de FORMAS distintas = juegos de planchas únicos necesarios.
    Cada forma tiene contenido diferente y se imprime como tiraje separado.
    """
    return ceil(total_pages / pages_per_sheet)

# pages_per_sheet = cabida_por_cara × 2  (tiro + retiro)

# EJEMPLOS:
# Revista 32 páginas, cabida 8 pág/cara, pliego 61×90:
#   pages_per_sheet = 8 × 2 = 16
#   num_formas = ceil(32 / 16) = 2 formas

# Volante 1 página, 1 sola cara:
#   pages_per_sheet = cabida × 1 (solo tiro)
#   num_formas = 1 siempre

# Portada (4 páginas), vuelta de bandera, cabida 2/cara:
#   pages_per_sheet = 2 × 2 = 4
#   num_formas = ceil(4/4) = 1 forma
```

---

## 5. Cálculo de Planchas ✅ REGLA CONFIRMADA

```python
def calcular_planchas(
    num_forms: int,
    colors_front: int,
    colors_back: int,
    is_vuelta_bandera: bool = False,
    plate_price: float = 300.0,  # MXN por plancha
) -> dict:
    """
    REGLA CONFIRMADA POR EL USUARIO:
    - Planchas = num_formas × (colores_frente + colores_reverso)
    - Excepción: vuelta de bandera → planchas = num_formas × colores (no × 2)
    """
    if is_vuelta_bandera:
        plates_per_form = colors_front     # Mismas planchas sirven para ambos lados
    else:
        plates_per_form = colors_front + colors_back

    total_plates = num_forms * plates_per_form
    total_cost = total_plates * plate_price

    return {
        "num_forms": num_forms,
        "plates_per_form": plates_per_form,
        "total_plates": total_plates,
        "total_cost": total_cost,
    }

# EJEMPLOS CONFIRMADOS:
#
# Interiores revista 32 páginas, 4+4 colores, 2 formas:
#   plates_per_form = 4 + 4 = 8
#   total_plates = 2 × 8 = 16 planchas → $4,800 MXN ✓
#
# Portada, 4 colores, vuelta de bandera, 1 forma:
#   plates_per_form = 4
#   total_plates = 1 × 4 = 4 planchas → $1,200 MXN ✓
#
# Volante 4+0 colores, 1 forma:
#   plates_per_form = 4 + 0 = 4
#   total_plates = 1 × 4 = 4 planchas → $1,200 MXN ✓
#
# Job completo (portada + interiores):
#   4 + 16 = 20 planchas → $6,000 MXN ✓
```

---

## 6. Cálculo de Pliegos de Papel ✅ REGLA CONFIRMADA

```python
from math import ceil

def calcular_pliegos(
    copies: int,            # Ejemplares a producir (ej: 1000)
    num_forms: int,         # Formas únicas (ej: 2 para 32 páginas)
    min_waste_per_side: int = 150,  # Pliegos mínimos de merma por cara
    waste_pct: float = 0.10,        # % del tiraje como merma adicional
) -> dict:
    """
    REGLA CONFIRMADA:
    - Forma 1 (págs 1-16): se imprimen copies pliegos
    - Forma 2 (págs 17-32): se imprimen copies pliegos más
    - Total pliegos = num_formas × copies (+ merma)
    
    Merma se calcula POR FORMA (cada cambio de planchas = nuevo arranque)
    """
    sheets_per_form = copies

    # Merma por forma: máximo entre mínimo fijo y porcentaje del tiraje
    # El "× 2" es porque cada pliego tiene 2 caras (tiro + retiro)
    waste_fixed = min_waste_per_side * 2   # 300 pliegos mínimo por forma
    waste_variable = ceil(copies * waste_pct)
    waste_per_form = max(waste_fixed, waste_variable)

    total_production_sheets = num_forms * copies
    total_waste_sheets = num_forms * waste_per_form
    total_sheets = total_production_sheets + total_waste_sheets

    return {
        "sheets_per_form": sheets_per_form,
        "num_forms": num_forms,
        "waste_per_form": waste_per_form,
        "total_production_sheets": total_production_sheets,
        "total_waste_sheets": total_waste_sheets,
        "total_sheets": total_sheets,
    }

# EJEMPLO: 1000 revistas, 32 páginas, 2 formas, tiro/retiro:
#   sheets_per_form = 1000
#   waste_fixed = 150 × 2 = 300
#   waste_variable = 1000 × 0.10 = 100
#   waste_per_form = max(300, 100) = 300
#   total_production_sheets = 2 × 1000 = 2000
#   total_waste_sheets = 2 × 300 = 600
#   total_sheets = 2600 pliegos de papel
```

---

## 7. Cálculo de Tiros de Prensa

```python
def calcular_tiros_prensa(
    total_sheets: int,     # Pliegos totales (con merma)
    num_sides: int = 2,    # 2 para tiro/retiro, 1 para solo tiro
) -> int:
    """
    Tiros = pliegos × lados impresos
    Cada tiro = una pasada por la prensa
    """
    return total_sheets * num_sides

# EJEMPLO:
# 2600 pliegos, tiro y retiro → 5200 tiros totales de prensa
# Precio $4,500/millar → costo impresión = 5.2 × 4,500 = $23,400 MXN
```

---

## 8. Cálculo Completo por Renglón

Un renglón = una componente de la cotización (portada O interiores).
La cotización final suma todos los renglones.

```python
def calcular_costo_renglon(
    copies: int,
    piece_width_cm: float,
    piece_height_cm: float,
    total_pages: int,
    colors_front: int,
    colors_back: int,
    paper: Paper,
    press: Press,
    ink: Ink,
    product_type: ProductType,
    laminate: Optional[Laminate],
    is_vuelta_bandera: bool = False,
    utility_pct: float = 0.0,
    commission_pct: float = 0.0,
) -> RenglonResult:

    # 1. Imposición
    cabida, orientation = calcular_cabida(
        piece_width_cm, piece_height_cm,
        press.print_width_cm, press.print_height_cm,
        press.gutter_cm
    )

    # 2. Formas
    num_sides_printed = 2 if colors_back > 0 else 1
    pages_per_sheet = cabida * num_sides_printed
    num_forms = ceil(total_pages / pages_per_sheet) if total_pages > 1 else 1

    # 3. Pliegos (con merma)
    pliegos = calcular_pliegos(copies, num_forms, press.min_waste_sheets, press.waste_percentage)
    total_sheets = pliegos["total_sheets"]

    # 4. Planchas
    planchas = calcular_planchas(num_forms, colors_front, colors_back, is_vuelta_bandera)

    # 5. Tiros de prensa
    tiros = calcular_tiros_prensa(total_sheets, num_sides_printed)

    # 6. Costos individuales
    costo_papel = total_sheets * paper.price_per_sheet
    costo_planchas = planchas["total_cost"]
    costo_impresion = (tiros / 1000) * press.price_per_thousand
    costo_tinta = calcular_costo_tinta(tiros, colors_front + colors_back, paper, ink)
    costo_acabados = calcular_acabados(copies, total_pages, product_type, pliegos)
    costo_laminado = calcular_laminado(total_sheets, paper, laminate) if laminate else 0

    # 7. Total
    subtotal = (costo_papel + costo_planchas + costo_impresion +
                costo_tinta + costo_acabados + costo_laminado)
    total = subtotal * (1 + utility_pct/100) * (1 + commission_pct/100)
    unit_price = total / copies

    return RenglonResult(
        cabida=cabida,
        orientation=orientation,
        num_forms=num_forms,
        total_plates=planchas["total_plates"],
        total_sheets=total_sheets,
        total_press_passes=tiros,
        cost_lines=[
            CostLine("Papel", total_sheets, paper.price_per_sheet, costo_papel),
            CostLine("Planchas", planchas["total_plates"], 300.0, costo_planchas),
            CostLine("Impresión", tiros/1000, press.price_per_thousand, costo_impresion),
            CostLine("Tinta", ..., ink.price_per_kg, costo_tinta),
            *acabados_lines,
        ],
        subtotal=subtotal,
        total=total,
        unit_price=unit_price,
    )
```

---

## 9. Ejemplo Completo Validado

**Job: 1000 revistas, 32 páginas interiores + portada, carta, 4+4 colores**

### Renglón 1: Interiores (Bond 61×90 75gr, regular tiro/retiro)
```
Cabida: 8 páginas/cara (confirmado por usuario)
Pages/sheet: 16 | Formas: 2 | Ejemplares: 1000

Pliegos:
  Producción: 2 × 1000 = 2000
  Merma: 2 × max(300, 100) = 600
  Total: 2600 pliegos @ $0.90/pliego = $2,340

Planchas:
  2 formas × 8 planchas = 16 planchas @ $300 = $4,800

Impresión:
  2600 × 2 tiros = 5200 tiros
  5.2 millares @ $4,500 = $23,400

[+ Tinta, Acabados, etc.]
```

### Renglón 2: Portada (Couché 61×90 300gr, vuelta de bandera)
```
Cabida: 2 portadas/cara (tamaño portada = 43×27.9 en pliego 62×90)
Pages/sheet: 4 | Formas: 1 | Ejemplares: 1000

Pliegos:
  Producción: 1 × 1000 = 1000
  Merma: 1 × 300 = 300
  Total: 1300 pliegos @ $2.60/pliego = $3,380

Planchas:
  1 forma × 4 planchas (vuelta de bandera) = 4 planchas @ $300 = $1,200

Impresión:
  1300 × 2 tiros = 2600 tiros
  2.6 millares @ $4,500 = $11,700
```

---

## 10. Casos Especiales

### Volante simple (1 página, 1 cara)
```python
total_pages = 1
colors_back = 0
num_forms = 1
num_sides = 1  # Solo tiro
pages_per_sheet = cabida × 1
```

### Flyer doble cara (2 páginas, tiro y retiro)
```python
total_pages = 2
colors_back > 0
num_forms = 1  # Mismo contenido frente/reverso de todos los flyers
num_sides = 2  # Tiro + retiro
pages_per_sheet = cabida × 2
```

### Libro con portada separada
- Portada = Renglón 1 (couché grueso, vuelta de bandera)
- Interiores = Renglón 2 (bond, regular tiro/retiro)
- Se suman para el total de la cotización

---

**Última actualización**: 2026-02-26  
**Estado**: Reglas confirmadas por usuario — listo para implementar  
**Autor**: Sesión de arquitectura con LLM + validación directa del cliente
