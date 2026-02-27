# Especificación — Procesos de Post-Prensa

**Fecha:** 2026-02-27
**Estado:** Borrador — Tarifas pendientes de confirmar con usuario

---

## 🎯 Objetivo

Modelar y costear todos los procesos que ocurren DESPUÉS de la impresión:
1. Doblado
2. Corte / Troquelado
3. Encuadernación
4. Acabados (laminado, barniz UV, foil)

---

## 1. DOBLADO (Folding)

### Tipos de Doblez

| Nombre | Dobleces | Páginas resultantes | Uso típico |
|--------|----------|----------------------|-----------|
| Doblez simple (V) | 1 | 4 páginas | Folleto simple, díptico |
| Doblez carta / C-fold | 2 | 6 páginas | Tríptico, carta comercial |
| Doblez Z / Acordeón | 2 | 6 páginas | Tríptico desplegable |
| Doblez francés / Cruz | 2 | 8 páginas | Folleto cuádruple |
| Doblez libro / Paralelo | 3 | 16 páginas | Cuadernillos para encuadernación |

**Regla física:** máximo 3 dobleces prácticos por pliego.

### Modelo de Datos

```python
class FoldingType(BaseModel):
    id: int
    name: str                # "simple", "carta", "z", "frances", "libro"
    folds_count: int         # Número de dobleces (1, 2 o 3)
    pages_result: int        # Páginas resultantes
    cost_per_thousand: float # Costo por millar de piezas (MXN)
```

### ⚠️ Tarifas Pendientes — Preguntar al Usuario

| Tipo de Doblez | Costo por Millar | Confirmado |
|----------------|------------------|-----------|
| Doblez simple (1 doblez) | $??? | ❌ |
| Doblez tríptico (2 dobleces) | $??? | ❌ |
| Doblez cruz/francés (2 dobleces perpendiculares) | $??? | ❌ |
| Doblez libro (3 dobleces) | $??? | ❌ |

**Confirmado por usuario:** El doblado se cobra **por millar de piezas**.

### Fórmula de Costo

```
costo_doblado = ceil(cantidad / 1000) × costo_por_millar_del_tipo
```

---

## 2. CORTE (Trimming)

### Tipos de Corte

| Tipo | Descripción | Variable de costo |
|------|-------------|-------------------|
| Guillotina simple | Corte recto (1 corte) | Por millar |
| Corte triple | 3 cortes: cabeza + pie + lomo abierto | Por millar |
| Troquelado estándar | Forma especial predefinida | Por millar |
| Troquelado especial | Forma única — requiere fabricar troquel | Por millar + costo de herramental |

### ⚠️ Tarifas Pendientes

| Operación | Costo | Confirmado |
|-----------|-------|-----------|
| Guillotina (por millar) | $??? | ❌ |
| Corte triple (por millar) | $??? | ❌ |
| Troquelado (por millar) | $??? | ❌ |
| Fabricación de troquel (costo único) | $??? | ❌ |

---

## 3. ENCUADERNACIÓN (Binding)

### 3.1 Grapa / Saddle Stitch

**Proceso:**
1. Pliego de portada → doblado
2. Pliegos de interiores → doblados
3. Anillado / grapado en el lomo
4. Corte triple (cabeza + pie + lomo)

**Rango típico:** 4 a 64 páginas
**Limitación:** A más páginas, el lomo se abulta y la grapa no cierra bien

```python
class BindingGrapa(BaseModel):
    min_pages: int = 4
    max_pages: int = 64
    cost_per_thousand: float  # Costo por millar de piezas
    includes_triple_cut: bool  # ¿El precio incluye corte triple?
```

### 3.2 Fresado / Perfect Binding (Hot-Melt)

**Proceso:**
1. Pliegos de interiores → doblados → cuadernillos
2. Cuadernillos → apilados → fresado del lomo
3. Aplicación de cola Hot-Melt en el lomo
4. Pegado de portada (papel diferente)
5. Corte triple

**Cálculo del lomo:**
```
grosor_lomo_mm = (total_páginas_interiores × gramaje_papel_g) / 2000
```

**Rango típico:** 48+ páginas

```python
class BindingPerfect(BaseModel):
    min_pages: int = 48
    cost_per_mm_spine: float    # Costo por mm de lomo × millar
    cost_per_thousand: float    # Costo fijo por millar (setup)
```

### 3.3 Wire-O / Espiral

**Proceso:**
1. Páginas → corte al tamaño final
2. Perforado de todos los pliegos
3. Inserción del espiral metálico o plástico

**Variable de costo:** Tamaño del espiral (diámetro en mm), que depende del grosor del bloque

```python
class BindingWireO(BaseModel):
    spine_thickness_mm: float   # Grosor del bloque
    spiral_size_mm: float       # Diámetro del espiral
    cost_per_piece: float       # Costo por pieza (o por millar)
```

### 3.4 Cosido / Thread Sewn

**Proceso:** Se cosen cuadernillos con hilo antes de pegar portada.
**Uso:** Libros de lujo, Pastas duras (hardcover)

### ⚠️ Tarifas de Encuadernación Pendientes

| Tipo | Unidad de Cobro | Costo | Confirmado |
|------|----------------|-------|-----------|
| Grapa | Por millar | $??? | ❌ |
| Fresado/Perfect | Por millar + mm de lomo | $??? | ❌ |
| Wire-O/Espiral | Por pieza o por tamaño | $??? | ❌ |
| Cosido | Por millar | $??? | ❌ |

---

## 4. ACABADOS (Finishing)

### 4.1 Laminado

| Tipo | Descripción | Unidad de cobro |
|------|-------------|----------------|
| Laminado Brillante | Film transparente brillante | Por m² |
| Laminado Mate | Film mate antirreflejo | Por m² |
| Soft Touch | Film suave al tacto | Por m² |

**Fórmula:**
```
area_m2 = (ancho_cm × alto_cm / 10000) × cantidad
costo_laminado = area_m2 × precio_por_m2
```

### 4.2 Barniz UV

| Tipo | Descripción | Unidad de cobro |
|------|-------------|----------------|
| Barniz UV Total | Cubre toda la superficie | Por m² |
| Barniz UV Selectivo | Solo áreas específicas (a registro) | Por m² + setup |

### 4.3 Foil / Estampado

| Tipo | Descripción | Unidad de cobro |
|------|-------------|----------------|
| Foil Dorado | Estampado metálico dorado | Por m² + herramental |
| Foil Plata | Estampado metálico plateado | Por m² + herramental |

### ⚠️ Tarifas de Acabados Pendientes

| Acabado | Unidad | Precio | Confirmado |
|---------|--------|--------|-----------|
| Laminado Brillante | Por m² | $??? | ❌ |
| Laminado Mate | Por m² | $??? | ❌ |
| Soft Touch | Por m² | $??? | ❌ |
| Barniz UV Total | Por m² | $??? | ❌ |
| Barniz UV Selectivo | Por m² | $??? | ❌ |
| Foil Dorado | Por m² | $??? | ❌ |

---

## 5. Flujo Completo — Ejemplo Revista

```
ENTRADA: 2,000 Revistas, 32 páginas, 21.6×27.9 cm (carta)

IMPRESIÓN:
  ├── Portada: Couche 250g, 4+4 colores
  │   ├── Planchas: 8 (4 frente + 4 reverso)
  │   ├── Pliegos: ~2,100 (2,000 + 5% merma)
  │   └── Costo impresión: pliegos/1000 × colores × precio_millar
  └── Interiores: Bond 90g, 4+4 colores
      ├── Planchas: 32 (16 páginas × 2 lados = 32 planchas)
      ├── Pliegos: ~16,800 (16 hojas × 2,000 + merma)
      └── Costo impresión: idem

POST-PRENSA:
  ├── Doblado portada: 1 doblez → $X/millar
  ├── Doblado interiores: 3 dobleces → $X/millar
  ├── Encuadernación grapa: $X/millar
  └── Corte triple: $X/millar

ACABADOS:
  └── Laminado brillo portada: area_m2 × precio_m2

TOTAL = Impresión + Papel + Post-Prensa + Acabados
```

---

## 6. Modelo de Datos Propuesto

```python
# Tabla: folding_types
class FoldingType:
    id, name, folds_count, pages_result, cost_per_thousand

# Tabla: binding_types
class BindingType:
    id, name, min_pages, max_pages
    cost_per_thousand, cost_per_mm_spine (para fresado)
    includes_cut  # ¿Incluye corte triple?

# Tabla: finishing_types (actualizar existente)
class FinishingType:
    id, name, unit  # "m2", "millar", "pieza"
    cost_per_unit
    has_setup_cost  # Para troquelado, foil, etc.
    setup_cost

# En QuoteItem — campos nuevos:
folding_type_id: Optional[int]
binding_type_id: Optional[int]
finishing_type_id: Optional[int]

# Para paginados:
interior_sections: List[InteriorSection]
cover_paper_id: Optional[int]
```

---

## 7. Preguntas Pendientes para el Usuario

**Prioridad ALTA — bloquean el diseño:**

1. ¿Cuánto cobras por millar de doblado simple (1 doblez)?
2. ¿Cuánto cobras por millar de encuadernación a grapa? ¿Incluye el corte triple?
3. ¿Haces fresado en tu imprenta o lo subcontratas? ¿Cómo calculas el costo?
4. ¿Ofreces Wire-O/espiral? ¿Cómo lo cobras?
5. ¿El laminado lo cobras por m² o por pieza/millar?
6. ¿Tienes troquelado? ¿Fabricas el troquel o el cliente lo paga aparte?
