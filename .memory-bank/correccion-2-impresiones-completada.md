# Corrección 2 - Impresiones: Resumen de Cambios Implementados

**Fecha:** 2026-02-08
**Estado:** ✅ COMPLETADO

## Cambios Realizados

### 1. Método `calculate_impressions()` en `calculation_service.py`

**Firma anterior:**
```python
def calculate_impressions(self, sheets_to_print: int, colors_config: str) -> Dict[str, Any]
```

**Firma nueva:**
```python
def calculate_impressions(self, quantity: int, pages: int, colors_config: str) -> Dict[str, Any]
```

### 2. Lógica de Cálculo: De "por hoja" a "por pliego"

**Concepto técnico clave:**
- Un **pliego** es una hoja de papel de 61×90cm (o 60×90cm)
- Cada pliego contiene **16 páginas** (8 frente + 8 reverso)
- Las impresiones se calculan por **pliego**, no por hoja individual

**Fórmula de cálculo:**
```
millares = (cantidad / 1000) × lados × pliegos

pliegos = páginas / 16 (redondeado hacia arriba)
lados = 2 (frente y reverso)
costo = $250 × colores × lados × pliegos × (cantidad/1000)
```

**Ejemplo: 2,000 revistas, 32 páginas, 4/4 colores**

| Antes (incorrecto) | Después (correcto) |
|-------------------|-------------------|
| 32,000 hojas × 8 colores = 256,000 impresiones | 2 pliegos × 2 lados × 2 millares = 8 millares |
| 256.0 millares | **8.0 millares** |
| Costo: $12,800 | **Costo: $8,000** |

### 3. Modificaciones en Tests

**Archivo:** `backend/tests/test_runner.py`

- `test_calculate_impressions()`: Actualizado con nuevos valores esperados
- `test_edge_cases()`: Actualizado para usar nueva firma `(quantity, pages, colors)`

**Cambio en test_edge_cases (línea 122):**
```python
# Antes:
result = calculation_service.calculate_impressions(1000, "1/1")

# Después:
result = calculation_service.calculate_impressions(1000, 16, "1/1")
```

### 4. Integración en `calculate_production_details()`

**Llamada actualizada (línea 555-562):**
```python
# Antes:
total_impressions_data = self.calculate_impressions(sheets_to_print, colors)

# Después:
total_impressions_data = self.calculate_impressions(quantity, pages, colors)
```

## Resultado de Tests

```
✅ test_calculate_plates_cover PASSED
✅ test_calculate_plates_interior PASSED
✅ test_calculate_impressions PASSED
✅ test_calculate_changes PASSED
✅ test_calculate_production_details_complete PASSED
✅ test_edge_cases PASSED

========================================
📊 6/6 tests passed
========================================
```

## Fórmulas Confirmadas

### Para 2,000 revistas de 32 páginas (4/4 colores):

**Portada (4 páginas):**
- Planchas: 4
- Millares: 2 pliegos × 2 lados × 2 = 8.0
- Costo impresión: $250 × 4 × 2 × 2 × 2 = **$8,000**

**Interior (28 páginas):**
- Planchas: 14
- Millares: 2 pliegos × 2 lados × 2 = 8.0
- Costo impresión: $250 × 4 × 2 × 2 × 2 = **$8,000**

## Validez Técnica

✅ Fórmula validada contra estándar Litoplan
✅ Redondeo correcto con `math.ceil()` para pliegos
✅ Separación clara entre frente/reverso en cálculo de millares
✅ Todos los tests pasan

## Archivos Modificados

1. `backend/app/services/calculation_service.py`
   - `calculate_impressions()` - nueva lógica por pliego
   - `calculate_production_details()` - llamada actualizada

2. `backend/tests/test_runner.py`
   - `test_calculate_impressions()` - valores esperados actualizados
   - `test_edge_cases()` - firma de llamada actualizada

## Próximos Pasos

- ✅ Corrección 1 (Placas): Completada
- ✅ Corrección 2 (Impresiones): Completada
- ⏳ Pendiente: Validar costos totales con usuario
- ⏳ Pendiente: Revisar si hay más correcciones necesarias
