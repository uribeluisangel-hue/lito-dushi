# Diagrama de Imposición y Flujo de Pliegos

## 📐 Conceptos de Impresión Offset

### 1. Estructura del Pliego de Imprenta

```
┌─────────────────────────────────────────────────────────────────┐
│                        PLIEGO DE PAPEL                          │
│                    (Ejemplo: 70 x 100 cm)                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   ┌──────────┐                                                  │
│   │  GUÍA    │ ←─────────── Margen no usable (pinza)          │
│   └──────────┘                                                  │
│   │ ◯ ◯ ◯ ◯  │ ←── Área útil restando guías                   │
│   │ ◯ ◯ ◯ ◯  │                                                  │
│   │ ◯ ◯ ◯ ◯  │ ←── Piezas/páginas a imprimir                  │
│   │ ◯ ◯ ◯ ◯  │                                                  │
│   │ ◯ ◯ ◯ ◯  │                                                  │
│   └──────────┘                                                  │
│   │  GUÍA    │                                                  │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 2. Elementos del Pliego

| Elemento | Descripción | Ejemplo |
|----------|-------------|---------|
| **Pliego completo** | Tamaño original del papel | 70×100 cm |
| **Guía** | Margen en bordes (no se imprime) | 0.5 - 1.0 cm |
| **Pinza** | Espacio para sujetar el papel | 2.0 cm |
| **Medianil** | Espacio entre piezas | 0.6 cm |
| **Área imprimible** | Área donde se imprime | print_width × print_height |
| **Piezas por pliego** | Número de páginas que caben | Depends on size |

### 3. Fórmula de Cabida

```
cabida = columnas × filas

columnas = floor((ancho_util + medianil) / (ancho_pieza + medianil))
filas    = floor((alto_util + medianil) / (alto_pieza + medianil))

donde:
  ancho_util = ancho_prensa - (2 × guía)
  alto_util  = alto_prensa  - (2 × guía)
```

### 4. Ejemplo: Revista 32 páginas en Heidelberg 72x102

**Parámetros de la Prensa:**
- Área imprimible: 68×98 cm
- Guía: 1.0 cm (cada lado)
- Medianil: 0.6 cm

**Parámetros de la Página:**
- Tamaño: 21.6×27.9 cm (carta)

**Cálculo:**
```
Ancho útil: 68 - (2 × 1.0) = 66 cm
Alto útil:  98 - (2 × 1.0) = 96 cm

Columnas: floor((66 + 0.6) / (21.6 + 0.6)) = floor(66.6/22.2) = 2
Filas:    floor((96 + 0.6) / (27.9 + 0.6)) = floor(96.6/28.5) = 3

Cabida = 2 × 3 = 6 páginas por cara
```

### 5. Distribución del Pliego (6 páginas)

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                  │
│   ┌────────┐ ┌────────┐ ┌────────┐                              │
│   │ PÁG 1  │ │ PÁG 2  │ │ PÁG 3  │                              │
│   │   ↓    │ │   ↓    │ │   ↓    │                              │
│   └────────┘ └────────┘ └────────┘                              │
│   ┌────────┐ ┌────────┐ ┌────────┐                              │
│   │ PÁG 6→ │ │ PÁG 5→ │ │ PÁG 4→ │  ← Vuelta de bandera     │
│   │ (rev)  │ │ (rev)  │ │ (rev)  │                              │
│   └────────┘ └────────┘ └────────┘                              │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

### 6. Flujo de Producción

```
┌─────────────────────────────────────────────────────────────────────┐
│                        FLUJO DE PRODUCCIÓN                         │
└─────────────────────────────────────────────────────────────────────┘

1. COTIZACIÓN
   ├── Especificaciones del trabajo (páginas, colores, cantidad)
   ├── Selección de papel óptimo
   └── Cálculo de costos

2. IMPOSICIÓN
   ├── Determinar cabida (piezas por pliego)
   ├── Calcular formas necesarias
   └── Distribución de páginas en pliegos

3. PRODUCCIÓN DE PLANCAS
   ├── Una plancha por forma
   └── Costo: num_formas × precio_plancha

4. IMPRESIÓN
   ├── Pliegos de producción = cantidad / cabida
   ├── Pliegos de merma (setup)
   └── Tiros totales = producción + merma

5. POST-IMPRESIÓN
   ├── Corte (si el pliego es más grande que el producto)
   ├── Acabados (laminado, barniz, etc.)
   └── Encuadernación (si es libro/revista)

6. ACABADOS
   ├── Corte final
   ├── Plegado (si aplica)
   ├── Engrapado / Cosido
   └── Empaque
```

### 7. Cálculo de Pliegos

```python
# Cálculo de pliegos necesarios
pliegos_produccion = ceil(cantidad / units_per_sheet)

# Merma (pliegos desperdiciados en setup)
merma_fija = press.min_waste_sheets  # Ej: 150 pliegos
merma_adicional = ceil(pliegos_produccion * press.waste_percentage)

pliegos_totales = pliegos_produccion + merma_fija + merma_adicional
```

### 8. Tipos de Impresión

| Tipo | Descripción | Planchas |
|------|-------------|----------|
| **Solo frente** | Una cara impresa | num_forms × colors_front |
| **Frente y vuelta** | Doble cara normal | num_forms × (colors_front + colors_back) |
| **Work and Turn** | Vuelta de bandera | num_forms × colors_front |

### 9. Ejemplo Completo: Revista 32 páginas

```
Especificaciones:
- 32 páginas (16 hojas)
- Tamaño: 21.6×27.9 cm
- 4 colores frente, 4 colores atrás
- Cantidad: 1,000 ejemplares

Cálculos:
- Cabida: 6 páginas por cara
- Formas interiores: 16 páginas / 6 = 3 formas
- Formas portada: 4 páginas / 6 = 1 forma
- Total formas: 4

Planchas:
- Interiores: 3 × 8 colores = 24 planchas
- Portada: 1 × 8 colores = 8 planchas
- Total: 32 planchas

Pliegos:
- Pliegos producción: ceil(1000 × 2 / 6) = 334 pliegos
- Merma: 150 + ceil(334 × 0.10) = 150 + 34 = 184
- Total pliegos: 334 + 184 = 518 pliegos

Tiros:
- Tiros producción: 518 × 2 caras = 1,036 tiros
- Costo impresión: (1036 / 1000) × 8 × $300 = $2,488
```

### 10. Resumen de Costos

| Concepto | Fórmula | Ejemplo |
|----------|---------|---------|
| **Papel** | pliegos × precio_pliego | 518 × $2.45 = $1,269 |
| **Planchas** | num_planchas × precio | 32 × $300 = $9,600 |
| **Impresión** | (tiros/1000) × colores × precio_millar | (1036/1000) × 8 × $300 = $2,488 |
| **Tinta** | NO se cobra (incluida en impresión) | $0 |
| **Acabados** | Según tipo de acabado | Variable |
| **Total** | Sumatoria de costos | $13,357 + acabados |

---

**Nota**: El precio de impresión es por millar POR COLOR, sin incluir merma.
