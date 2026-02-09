# Fórmulas de Cálculo de Material (PAPEL) - Litoplan

## 1. CÁLCULO DE PLIEGOS NECESARIOS

### Fórmula Matemática
```
pliegos_necesarios = ceil((cantidad × páginas) / páginas_por_pliego) + merma
```

### Variables
- `machine_width`: ancho de la máquina en cm
- `machine_height`: alto de la máquina en cm
- `final_width`: ancho final del producto en cm
- `final_height`: alto final del producto en cm
- `quantity`: cantidad de copias
- `pages`: páginas por copia
- `waste_percentage`: porcentaje de merma (default 10%)

### Ejemplo Numérico
```
Datos:
- Máquina: 68×98 cm
- Final: 21×29.7 cm (carta)
- Cantidad: 2000 copias
- Páginas: 32 páginas

Cálculo:
machine_area = 68 × 98 = 6,664 cm²
final_area = 21 × 29.7 = 623.7 cm²

páginas_por_pliego = floor(6664 / 623.7) = floor(10.68) = 10 páginas por pliego

total_páginas_imprimir = 2000 × 32 = 64,000 páginas

pliegos_a_imprimir = ceil(64,000 / 10) = 6,400 pliegos

merma = ceil(6400 × 0.1) = 640 pliegos

total_pliegos_comprar = 6,400 + 640 = 7,040 pliegos
```

### Código Python
```python
from math import floor, ceil

def calcular_pliegos_necesarios(machine_width, machine_height, final_width, final_height, quantity, pages, waste_percentage=10.0):
    machine_area = machine_width * machine_height
    final_area = final_width * final_height
    
    if final_area == 0:
        raise ValueError("El área final no puede ser cero")
    
    páginas_por_pliego = floor(machine_area / final_area)
    
    if páginas_por_pliego == 0:
        raise ValueError("El tamaño final es demasiado grande para la máquina")
    
    total_páginas_imprimir = quantity * pages
    pliegos_a_imprimir = ceil(total_páginas_imprimir / páginas_por_pliego)
    
    pliegos_merma = ceil(pliegos_a_imprimir * (waste_percentage / 100))
    
    pliegos_a_comprar = pliegos_a_imprimir + pliegos_merma
    
    return {
        "páginas_por_pliego": páginas_por_pliego,
        "pliegos_a_imprimir": pliegos_a_imprimir,
        "pliegos_merma": pliegos_merma,
        "total_pliegos": pliegos_a_comprar
    }
```

## 2. CÁLCULO DE MERMA

### Fórmula Matemática
```
merma = ceil(pliegos_a_imprimir × (porcentaje_merma / 100))

### Ejemplo
```
pliegos_a_imprimir = 6,400
porcentaje_merma = 10.0

merma = ceil(6400 × 0.1) = 640 pliegos
```

### Código Python
```python
def calcular_merma(pliegos_a_imprimir, waste_percentage=10.0):
    return ceil(pliegos_a_imprimir * (waste_percentage / 100))
```

## 3. CÁLCULO DE COSTO DE MATERIAL

### Fórmula Matemática
```
costo_material = total_pliegos × precio_por_pliego
```

### Ejemplo
```
total_pliegos = 7,040
precio_por_pliego = $1.972

total_costo_material = 7040 × 1.972 = $13,882.88
```

### Código Python
```python
def calcular_costo_material(total_pliegos, cost_per_sheet):
    return total_pliegos * cost_per_sheet
```

## 4. CÁLCULO DE PRECIO DE VENTA CON MARGEN

### Fórmula Matemática
```
precio_venta = costo_material × (1 + margen/100))
```

### Ejemplo
```
costo_material = $13,882.88
margen = 20.0

precio_venta = 13882.88 × 1.20 = $16,659.46
```

### Código Python
```python
def calcular_precio_venta(costo_material, margin_percentage=20.0):
    margin_multiplier = 1 + (margin_percentage / 100))
    return costo_material * margin_multiplier