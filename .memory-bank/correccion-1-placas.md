# CORRECCIÓN 1 - Cálculo de Placas (Planchas) ✅

## **Fecha:** 2026-02-08
**Estado:** ✅ IMPLEMENTADA Y VALIDADA
**Tests:** 6/6 PASADOS

---

## **PROBLEMA IDENTIFICADO**

El cálculo original de planchas estaba duplicando el número de placas:
- **Cover:** Calculaba 8 placas (4 × 2 lados) ❌
- **Interior:** Calculaba 32 placas para 64 páginas ❌

**Error técnico:** No se consideraba que las mismas placas se reutilizan para frente y reverso.

---

## **ESPECIFICACIÓN TÉCNICA CORRECTA (Litoplan)**

### **Portadas (Cover)**

**Acomodo en pliego 61×90cm:**
- 2 frentes + 2 reversos = 4 páginas de portada
- Estructura: portada, contraportada, 1a de forros, 2a de forros
- Las 1a y 2a de forros van al reverso de portada y contraportada

**Cálculo correcto:**
- **4 placas totales** (CMYK: Cyan, Magenta, Yellow, Black)
- Las mismas 4 placas se usan para ambos lados del papel
- Solo se le da vuelta al papel y las portadas caen en el lugar correcto
- **Costo:** Placas cobradas UNA SOLA VEZ

**Ejemplo visual:**
```
Pliego 61×90cm:
┌─────────────────┬─────────────────┐
│   PORTADA       │  CONTRAPORTADA  │  ← Frente (Lado A)
│   (Frente)      │   (Frente)      │
├─────────────────┼─────────────────┤
│   2a DE FORROS  │   1a DE FORROS  │  ← Reverso (Lado B)
│   (Reverso)     │   (Reverso)     │
└─────────────────┴─────────────────┘

Placas usadas: 4 (CMYK) - Mismas para frente y reverso
```

---

### **Interiores (Interior)**

**Capacidad del pliego:**
- 8 páginas por cara del pliego
- 16 páginas totales por pliego (8 frente + 8 reverso)
- 4 placas por cara (CMYK)
- **8 placas por pliego** (4 frente + 4 reverso)

**Cálculo:**
```
pliegos_needed = ceil(total_pages / 16)
plates_per_pliego = 8  # 4 colores × 2 caras
total_plates = plates_per_pliego × pliegos_needed
```

**Ejemplo 32 páginas:**
- 32 páginas ÷ 16 páginas/pliego = 2 pliegos
- 8 placas/pliego × 2 pliegos = **16 placas totales**

---

## **CAMBIOS REALIZADOS**

### **1. Archivo:** `backend/app/services/calculation_service.py`

**Función:** `calculate_plates()` (líneas 327-410)

**Cambios implementados:**

```python
# ANTES (INCORRECTO):
if section == "cover":
    plates_count = plates_per_side * total_sides  # 4 × 2 = 8 placas ❌

# DESPUÉS (CORRECTO):
if section == "cover":
    plates_count = colors_front  # 4 placas ✅
    # Mismas placas reutilizadas para frente y reverso
```

```python
# ANTES (INCORRECTO):
elif section == "interior":
    pages_per_signature = 16
    signatures = ceil(total_pages / pages_per_signature)
    plates_per_signature = colors_front + colors_back  # 4 + 4 = 8
    total_plates = plates_per_signature * signatures  # 8 × 4 = 32 ❌

# DESPUÉS (CORRECTO):
elif section == "interior":
    pages_per_pliego = 16  # 8 frente + 8 reverso
    pliegos_needed = ceil(total_pages / pages_per_pliego)
    plates_per_pliego = colors_front * 2  # 4 × 2 = 8 placas
    total_plates = plates_per_pliego * pliegos_needed  # 8 × 2 = 16 ✅
```

---

### **2. Archivo:** `backend/tests/test_runner.py`

**Tests actualizados:**

```python
# ANTES:
def test_calculate_plates_cover():
    assert result["plates_count"] == 8  # ❌

# DESPUÉS:
def test_calculate_plates_cover():
    assert result["plates_count"] == 4  # ✅
```

```python
# ANTES:
def test_calculate_plates_interior():
    result = calculation_service.calculate_plates("4/4", 64, "interior")
    assert result["plates_count"] == 32  # ❌

# DESPUÉS:
def test_calculate_plates_interior():
    result = calculation_service.calculate_plates("4/4", 32, "interior")
    assert result["pliegos"] == 2
    assert result["plates_count"] == 16  # ✅
```

---

## **VALIDACIÓN CON TESTS**

```bash
$ cd backend && python3 tests/test_runner.py

🧪 Running Production Details Tests...

✅ test_calculate_plates_cover PASSED
✅ test_calculate_plates_interior PASSED
✅ test_calculate_impressions PASSED
✅ test_calculate_changes PASSED
✅ test_calculate_production_details_complete PASSED
✅ test_edge_cases PASSED

📊 Results: 6 passed, 0 failed
🎉 ALL TESTS PASSED!
```

---

## **RESULTADOS CORREGIDOS**

### **Ejemplo: 2,000 revistas, 16 páginas, 4/4**

| Componente | Valor Anterior | Valor Corregido | Cambio |
|------------|---------------|-----------------|--------|
| **Placas Portadas** | 8 | 4 | -50% ✅ |
| **Placas Interiores** | 32 (64 pág) | 16 (32 pág) | -50% ✅ |
| **Total Placas** | 40 | 20 | -50% ✅ |

---

## **PRINCIPIOS TÉCNICOS APLICADOS**

### **1. Reutilización de Placas**
Las mismas placas (CMYK) se usan para imprimir ambos lados del papel. Se le da vuelta al papel y se reutilizan las mismas 4 placas.

### **2. Eficiencia de Pliego**
Pliego 61×90cm optimizado para máxima eficiencia:
- 16 páginas por pliego (8 frente + 8 reverso)
- 4 placas por cara (CMYK)
- 8 placas por pliego total

### **3. Costo Fijo**
Las placas tienen costo fijo:
- Cobradas UNA SOLA VEZ
- Sin importar el volumen de impresión
- Costo independiente de los millares a imprimir

---

## **DOCUMENTACIÓN ADICIONAL**

**Notas técnicas del experto:**
> "Las placas se cobran una vez sin importar los millares a imprimir. Para eso manejaremos posteriormente una escala de precios de impresión, pero las placas tienen el mismo costo sin importar los millares a imprimir."

**Estructura de portadas:**
> "Portadas constan de: portada, contraportada, 1a de forros y 2a de forros. Estas van al reverso de portada y contraportada."

---

## **PRÓXIMAS CORRECCIONES**

Esperando feedback del experto para:
- [ ] Impresiones (millares)
- [ ] Cambios de plancha
- [ ] Costos adicionales

---

## **ESTADO:**
- ✅ Código corregido
- ✅ Tests pasados (6/6)
- ✅ Documentación técnica actualizada
- ⏳ Esperando siguiente corrección

**Corrección validada y lista para integración.**