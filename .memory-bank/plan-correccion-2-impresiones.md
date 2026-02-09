# 📋 PLAN DE CORRECCIÓN 2 - Cálculo de Impresiones

**Fecha:** 2026-02-08
**Estado:** Planificación
**Corrección:** Cálculo de impresiones por PLIEGO (no por hoja)

---

## **📊 PROBLEMA IDENTIFICADO**

### **Cálculo Actual (INCORRECTO):**
```python
# Basado en hojas individuales
impressions = sheets_to_print × colors_per_side
# Resultado: 32,000 hojas × 8 colores = 256,000 impresiones = 256.0 miles
# Costo: 256.0 × $50 = $12,800 (INCORRECTO)
```

### **Cálculo Correcto (por PLIEGO):**
```
Base: Pliegos de 16 páginas (8 frente + 8 reverso)
Millares totales: 8 (4 frente + 4 reverso para 2 pliegos)
Costo total: $8,000 (no $12,800)
Fórmula: $250 × 4 colores × 2 caras × 2 pliegos × 2 millares
```

---

## **📐 ESPECIFICACIONES TÉCNICAS**

### **Datos técnicos:**
- **Prensa máxima:** 68×98 cm
- **Papel óptimo Couche:** 60×90 cm
- **Capacidad por pliego:** 8 páginas frente + 8 reverso = 16 páginas
- **Costo base:** $250 por color por millar

### **Ejemplo: 2,000 revistas, 32 páginas**

**Paso 1: Pliegos necesarios**
```
32 páginas ÷ 16 páginas/pliego = 2 pliegos
```

**Paso 2: Millares por pliego**
```
2,000 revistas = 2 millares por pliego
Frente: 2 millares
Reverso: 2 millares
Total por pliego: 4 millares
```

**Paso 3: Total millares (2 pliegos)**
```
4 millares × 2 pliegos = 8 millares totales
(4 frente + 4 reverso)
```

**Paso 4: Costo por millar**
```
$250 × 4 colores = $1,000 por cara
$1,000 × 2 caras = $2,000 por pliego por millar
$2,000 × 2 pliegos = $4,000 por millar total
```

**Paso 5: Costo total**
```
$4,000 × 2 millares = $8,000 TOTAL
```

---

## **📝 CAMBIOS A REALIZAR**

### **1. Archivo:** `backend/app/services/calculation_service.py`

**Función:** `calculate_impressions()` (líneas 413-435)

**Cambios necesarios:**
- Eliminar cálculo basado en `sheets_to_print × colors`
- Agregar cálculo basado en **pliegos**
- Nuevos parámetros: `quantity`, `pages`, `colors_config`
- Calcular: `pliegos_needed`, `millares_por_pliego`, `total_millares`
- Retornar: `total_thousands` = 8 (no 256)

**Nueva firma:**
```python
def calculate_impressions(self, quantity: int, pages: int, colors_config: str) -> Dict[str, Any]:
```

### **2. Archivo:** `backend/tests/test_runner.py`

**Tests a actualizar:**
- `test_calculate_impressions()` - Valores esperados
- `test_calculate_production_details_complete()` - Valores integrados

**Valores nuevos esperados:**
- `total_thousands`: 8 (no 256.0)
- `total_impressions`: 8,000 (no 256,000)
- `total_cost`: $8,000 (no $12,800)

### **3. Archivo:** `backend/app/routers/quotes.py`

**Línea 841:** Actualizar llamada a `calculate_impressions()`
```python
# ANTES:
impressions = calculation_service.calculate_impressions(sheets_to_print, colors)

# DESPUÉS:
impressions = calculation_service.calculate_impressions(quantity, pages, colors)
```

---

## **✅ VALIDACIÓN ESPERADA**

### **Tests que deben pasar:**
1. `test_calculate_impressions()` - Nuevos valores: 8 millares
2. `test_calculate_production_details_complete()` - Costo total: $8,000

### **Resultado esperado:**
```bash
$ cd backend && python3 tests/test_runner.py

✅ test_calculate_impressions PASSED (8.0 miles)
✅ test_calculate_production_details_complete PASSED ($8,000)
🎉 ALL TESTS PASSED!
```

---

## **📊 COMPARACIÓN ANTES/DESPUÉS**

| Métrica | Antes (Incorrecto) | Después (Correcto) | Cambio |
|---------|-------------------|-------------------|--------|
| **Base cálculo** | Hojas individuales | Pliegos | - |
| **Millares totales** | 256.0 | 8.0 | -96.9% ✅ |
| **Costo total** | $12,800 | $8,000 | -37.5% ✅ |
| **Principio** | Por hoja | Por pliego | ✅ |

---

## **🎯 PRÓXIMOS PASOS**

1. ✅ **Planificación completa** (este documento)
2. ⏳ **Implementación** - Modificar código
3. ⏳ **Validación** - Ejecutar tests
4. ⏳ **Documentación** - Crear reporte de corrección

---

**¿Procedo con la implementación de esta corrección?**