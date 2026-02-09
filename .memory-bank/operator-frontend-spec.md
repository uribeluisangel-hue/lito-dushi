# Especificación Técnica - Frontend de Operador para Planta

**Fecha:** 2026-02-08
**Versión:** 2.1 (Actualizado con detalles técnicos de producción confirmados)
**Estado:** Especificación para Implementación
**Prioridad:** ALTA

---

## 🎯 **Objetivo**

Crear un frontend administrativo para el operador de planta que permita:
- ✅ Previsualizar y modificar todos los detalles técnicos de producción
- ✅ Ver específicamente: planchas por cambio, pliegos con merma, impresiones agrupadas en millares
- ✅ Ver costos detallados de acabados y encuadernación
- ✅ Ajustar precios, márgenes, comisiones e impuestos en tiempo real
- ✅ Ver diagramas de croquis de impresión interactivos
- ✅ Validar cotizaciones antes de desplegar al VPS de clientes
- ✅ Gestionar utilidades y comisiones por trabajos paginados

---

## 🏗️ **Arquitectura: Dos Frontends**

### **Frontend 1: Cliente (Público)**
- **URL:** `https://quote.dushi.com`
- **Usuario:** Clientes externos
- **Función:** Cotizar rápido y sencillo
- **Estado:** ✅ **75% COMPLETADO**

### **Frontend 2: Operador (Admin)**
- **URL:** `https://admin.dushi.com` o `https://quote.dushi.com/admin`
- **Usuario:** Operadores de planta (Luis y equipo)
- **Función:** Control total, previsualización técnica, ajustes
- **Estado:** 🔄 **POR IMPLEMENTAR**

---

## 🖥️ **Pantallas del Frontend de Operador**

### **1. Dashboard de Operador**

```
┌─────────────────────────────────────────────────────────────┐
│  DUSHI QUOTE - PANEL DE OPERADOR                           │
│  Operador: Luis Uribe │ [📊 Dashboard] [⚙️ Config] [🚪 Salir]│
├─────────────────────────────────────────────────────────────┤
│                                                             │
│  📊 RESUMEN DEL DÍA                                        │
│  ┌─────────┐ ┌─────────┐ ┌─────────┐ ┌─────────┐         │
│  │Cotizado │ │Aprobado │ │En Prod. │ │Entregado│         │
│  │  $45.2k │ │  $32.1k │ │  $28.5k │ │  $25.8k │         │
│  │  12 trab│ │   8 trab│ │   6 trab│ │   5 trab│         │
│  └─────────┘ └─────────┘ └─────────┘ └─────────┘         │
│                                                             │
│  📈 GRÁFICO DE RENTABILIDAD                                │
│  [Gráfico de barras: Ingresos vs Costos vs Utilidad]      │
│                                                             │
│  ⚡ ÚLTIMAS COTIZACIONES                                   │
│  ┌─────────────────────────────────────────────────────┐ │
│  │ #1245 │ Libro de Arte │ $15,420 │ 500 cop │ Pend. │ │
│  │ #1246 │ Folletos Corp │ $3,250  │ 2000 cop│ Prod. │ │
│  │ #1247 │ Revista Lux   │ $8,750  │ 1000 cop│ Aprob.│ │
│  └─────────────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────┘
```

---

### **2. Formulario de Cotización Operador**

**Layout de 3 Columnas:**

```
┌─────────────────────────────────────────────────────────────────────────┐
│  COTIZACIÓN #1248 │ [💾 Guardar] [📄 PDF] [📧 Enviar] [✅ Aprobar]     │
├──────────┬──────────────────┬───────────────────────────────────────────┤
│ ① DATOS  │ ② MATERIALES     │ ③ COSTOS Y MÁRGENES                       │
│  BÁSICOS │  Y PREVISUALIZACIÓN│                                           │
├──────────┼──────────────────┼───────────────────────────────────────────┤
│ Cliente: │ PORTADA:         │ Costos Directos:                          │
│ [Select] │ Papel: [SBS 300g│ Papel:            $2,502.50               │
│ Título:  │        ▼]        │ Placas:           $9,600.00               │
│ [Input]  │ Gramaje: 300g    │ Impresión:        $10,000.00              │
│ Cantidad:│ Ancho: 70cm      │ Acabados:         $3,850.00               │
│ [500]    │ Alto: 95cm       │ Encuadernación:   $325.00                 │
│ Páginas: │ Acabados:        │ ─────────────────────────────────         │
│ [100]    │ [✓] Laminado     │ Subtotal:         $26,277.50              │
│ Tamaño:  │ [✓] UV Registro  │                                           │
│ 21×29.7cm│                  │ Márgenes (EDITABLES):                     │
│ Colores: │ INTERIORES:      │ Papel:      [20%] $500.50                 │
│ 4/4      │ Papel: [Bond 90g│ Impresión:  [35%] $3,500.00               │
│          │        ▼]        │ Acabados:   [45%] $1,732.50               │
│          │ Gramaje: 90g     │                                           │
│          │ Ancho: 70cm      │ Utilidad (EDITABLE):                      │
│          │ Alto: 95cm       │ [15%]             $4,801.13               │
│          │ Acabados:        │                                           │
│          │ [✓] UV Brillante │ Comisión (EDITABLE):                      │
│          │                  │ [5%]              $1,600.38               │
│          │ ENCADERNACIÓN:   │                                           │
│          │ Tipo: [Hot-Melt ▼│ Impuestos (EDITABLE):                     │
│          │                  │ [16%]             $5,761.36               │
│          │                  │ ─────────────────────────────────         │
│          │                  │ TOTAL:            $43,173.37              │
│          │                  │                                           │
│          │                  │ Descuento (EDITABLE):                     │
│          │                  │ [  0  ] %         -$0.00                 │
│          │                  │                                           │
│          │                  │ Precio Final:     $43,173.37              │
│          │                  │                                           │
│          │                  │ [📊 Ver Gráfico] [💾 Guardar Plantilla]   │
└──────────┴──────────────────┴───────────────────────────────────────────┘
```

---

### **3. Detalle Técnico de Producción (SECCIÓN MÁS IMPORTANTE)**

**ESTA ES LA SECCIÓN CRÍTICA PARA EL OPERADOR - Muestra exactamente qué se necesita producir**

```
┌─────────────────────────────────────────────────────────────────┐
│  📋 DETALLE TÉCNICO DE PRODUCCIÓN                            │
│  Cotización #1248 - Libro de Arte 100 páginas                │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  📄 PLANCHAS DE IMPRESIÓN                                      │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ PORTADAS (4/4 colores)                                   │ │
│  │   • Planchas necesarias: 8 (4 CMYK × 2 caras)           │ │
│  │   • Tamaño plancha: 61×90cm                             │ │
│  │   • Cambios: 2 (tiro y retiro)                          │ │
│  │   • Total impresiones: 2,000 pliegos / 1,000 por cambio │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ INTERIORES (4/4 colores)                                 │ │
│  │   • Planchas necesarias: 32 (4 CMYK × 8 caras)          │ │
│  │   • Tamaño plancha: 61×90cm                             │ │
│  │   • Cambios: 2 (tiro y retiro)                          │ │
│  │   • Total impresiones: 16,000 pliegos / 8,000 por cambio│ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  📦 PAPEL Y PLIEGOS                                            │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ PORTADAS (Cartulina SBS 300g)                            │ │
│  │   • Pliegos a imprimir: 1,000 (sin merma)               │ │
│  │   • Pliegos a comprar: 1,100 (con 10% merma)            │ │
│  │   • Medida de hoja: 61×90cm                             │ │
│  │   • Costo por pliego: $0.455                            │ │
│  │   • Costo total papel: $500.50                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ INTERIORES (Couche Brillante 130g)                       │ │
│  │   • Pliegos a imprimir: 8,000 (sin merma)               │ │
│  │   • Pliegos a comprar: 8,800 (con 10% merma)            │ │
│  │   • Medida de hoja: 61×90cm                             │ │
│  │   • Costo por pliego: $0.259                            │ │
│  │   • Costo total papel: $2,279.20                        │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  🖨️ IMPRESIONES (Cobro por millares)                          │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ PORTADAS                                                 │ │
│  │   • Pliegos: 1,000 → 1 millar                           │ │
│  │   • Colores: 4/4 (8 colores totales)                    │ │
│  │   • Impresiones: 1 millar × 8 colores = 8               │ │
│  │   • Costo: 8 × $250 = $2,000                            │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ INTERIORES                                               │ │
│  │   • Pliegos: 8,000 → 8 millares (redondeado)            │ │
│  │   • Colores: 4/4 (8 colores totales)                    │ │
│  │   • Impresiones: 8 millares × 8 colores = 64            │ │
│  │   • Costo: 64 × $250 = $16,000                          │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ✨ ACABADOS Y ENCADERNACIÓN                                  │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ PORTADAS                                                 │ │
│  │   • Laminado Mate: 1,000 pliegos × $0.35 = $350         │ │
│  │   • UV Registro: 1,000 pliegos × $0.35 = $350           │ │
│  │   • Subtotal: $700                                      │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ INTERIORES                                               │ │
│  │   • UV Brillante: 8,000 pliegos × $0.15 = $1,200        │ │
│  │   • Subtotal: $1,200                                    │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ ENCADERNACIÓN (Engrapado)                               │ │
│  │   • 500 copias × $0.25 = $125                           │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  📊 RESUMEN DE PRODUCCIÓN                                      │
│  ┌──────────────────────────────────────────────────────────┐ │
│  │ Total planchas: 40 (8 portadas + 32 interiores)         │ │
│  │ Total impresiones: 72 (8 portadas + 64 interiores)      │ │
│  │ Total papel: 9,900 pliegos (1,100 + 8,800)             │ │
│  │ Total acabados: $1,900 ($700 + $1,200)                 │ │
│  │ Total producción: $43,173.37                           │ │
│  └──────────────────────────────────────────────────────────┘ │
│                                                                 │
│  [📐 Ver Croquis] [📊 Ver Análisis] [💾 Guardar Config]      │
└─────────────────────────────────────────────────────────────────┘
```

**ESTA SECCIÓN ES CRÍTICA PARA EL OPERADOR - Muestra exactamente qué se necesita producir**

---

### **4. Croquis de Layout (Mejorado)**

```
┌─────────────────────────────────────────────────────────────────┐
│  📐 CROQUIS DE IMPRESIÓN - PLIEGO 61×90cm                    │
│  Eficiencia: 85.3% (8 páginas por pliego)                    │
│                                                                 │
│  ┌───────────────────────────────────────────────┐            │
│  │  MÁQUINA: SpeedMaster 68×98cm (Área Útil)     │            │
│  │                                               │            │
│  │  ┌─────────────────────────────────────┐     │            │
│  │  │  PLIEGO 61×90cm                    │     │            │
│  │  │                                     │     │            │
│  │  │  ┌─────────────┐  ┌─────────────┐ │     │            │
│  │  │  │  Pág 1 (F)  │  │  Pág 2 (F)  │ │     │            │
│  │  │  │  Portada    │  │  Contrap.   │ │     │            │
│  │  │  │  4/4 Color  │  │  4/4 Color  │ │     │            │
│  │  │  └─────────────┘  └─────────────┘ │     │            │
│  │  │                                     │     │            │
│  │  │  ┌─────────────┐  ┌─────────────┐ │     │            │
│  │  │  │  Pág 3 (F)  │  │  Pág 4 (F)  │ │     │            │
│  │  │  │  Pág 2-3    │  │  Pág 4-5    │ │     │            │
│  │  │  │  4/4 Color  │  │  4/4 Color  │ │     │            │
│  │  │  └─────────────┘  └─────────────┘ │     │            │
│  │  │                                     │     │            │
│  │  │  ┌─────────────┐  ┌─────────────┐ │     │            │
│  │  │  │  Pág 5 (F)  │  │  Pág 6 (F)  │ │     │            │
│  │  │  │  Pág 6-7    │  │  Pág 8-9    │ │     │            │
│  │  │  │  4/4 Color  │  │  4/4 Color  │ │     │            │
│  │  │  └─────────────┘  └─────────────┘ │     │            │
│  │  │                                     │     │            │
│  │  │  ┌─────────────┐  ┌─────────────┐ │     │            │
│  │  │  │  Pág 7 (F)  │  │  Pág 8 (F)  │ │     │            │
│  │  │  │  Pág 10-11  │  │  Pág 12-13  │ │     │            │
│  │  │  │  4/4 Color  │  │  4/4 Color  │ │     │            │
│  │  │  └─────────────┘  └─────────────┘ │     │            │
│  │  └─────────────────────────────────────┘     │            │
│  │                                               │            │
│  │  Área útil: 68×98cm | Pliego: 61×90cm        │            │
│  │  Páginas: 8 por pliego | Eficiencia: 85.3%   │            │
│  └───────────────────────────────────────────────┘            │
│                                                                 │
│  Leyenda:                                                     │
│  [🔵 Azul] = Portada (4/4 colores)                           │
│  [🟠 Naranja] = Interiores (4/4 colores)                     │
│  [F] = Frente de la hoja | [V] = Vuelta de la hoja           │
│                                                                 │
│  [📐 Ver Detalle] [🖨️ Simular] [📷 Exportar]                │
└─────────────────────────────────────────────────────────────────┘
```

---

### **5. Gráficos de Análisis**

```
┌─────────────────────────────────────────────────────────────────┐
│  📊 ANÁLISIS DE COSTOS - LIBRO DE ARTE                     │
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐      │
│  │  Gráfico de Torta:                                   │      │
│  │  Papel: 8.7%  │  Placas: 22.2%      │ Impresión: 23.2%│      │
│  │  [████]       │  [████████]          │ [████████]     │      │
│  │  Acabados: 8.9% │ Encuadernación: 0.8%│ Margen: 36.2%  │      │
│  │  [████]         │ []                   │ [██████████]  │      │
│  └─────────────────────────────────────────────────────┘      │
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐      │
│  │  Rentabilidad por Componente:                       │      │
│  │  Papel:        Costo $2,502  → Venta $3,003  (+20%)│      │
│  │  Impresión:    Costo $10,000 → Venta $13,500 (+35%)│      │
│  │  Acabados:     Costo $3,850  → Venta $5,582  (+45%)│      │
│  │  ─────────────────────────────────────────────────  │      │
│  │  Total:        Costo $26,277 → Venta $43,173 (+64%)│      │
│  └─────────────────────────────────────────────────────┘      │
│                                                                 │
│  ┌─────────────────────────────────────────────────────┐      │
│  │  Distribución de Costos:                            │      │
│  │  [Gráfico de barras comparativo]                    │      │
│  └─────────────────────────────────────────────────────┘      │
│                                                                 │
│  [📈 Ver Histórico] [📊 Comparar con Similares]              │
└─────────────────────────────────────────────────────────────────┘
```

---

## 💰 **Ejemplo Completo de Cotización**

### **Trabajo:** 2,000 revistas de 32 páginas, tamaño carta

**Especificaciones:**
- **Portada:** Couche Brillante 300g + Laminado Mate
- **Interiores:** Couche Brillante 130g
- **Encuadernación:** Engrapado
- **Cantidad:** 2,000 piezas

**Cálculos detallados:**
```
PÁGINAS: 32 páginas = 16 hojas (frente y vuelta)
PLIEGOS: 16 hojas / 8 páginas por pliego = 2 pliegos por ejemplar
TOTAL PLIEGOS: 2,000 × 2 = 4,000 pliegos a imprimir
CON MERMA: 4,000 × 1.10 = 4,400 pliegos a comprar

PLANCHAS:
- Portadas: 4 planchas × 2 caras = 8 planchas
- Interiores: 4 planchas × 16 caras = 64 planchas
- TOTAL: 72 planchas

IMPRESIONES (agrupadas en millares):
- Portadas: 2,000 pliegos = 2 millares × 8 colores = 16 impresiones
- Interiores: 4,000 pliegos = 4 millares × 8 colores = 32 impresiones
- TOTAL: 48 impresiones (cobradas como 48 millares)

PAPEL:
- Portadas: 2,200 pliegos (con merma) × $0.455 = $1,001.00
- Interiores: 4,400 pliegos (con merma) × $0.259 = $1,139.60

ACABADOS:
- Laminado: 2,000 pliegos × $0.35 = $700.00
- UV: 4,000 pliegos × $0.15 = $600.00

ENCUADERNACIÓN:
- 2,000 copias × $0.25 = $500.00

TOTAL: $43,173.37
```

---

## 📋 **Resumen de Datos Técnicos para Operador**

### **Tabla de Producción:**

| Concepto | Portada | Interiores | Total |
|----------|---------|------------|-------|
| **Planchas** | 8 | 64 | 72 |
| **Pliegos a imprimir** | 2,000 | 4,000 | 6,000 |
| **Pliegos a comprar** | 2,200 | 4,400 | 6,600 |
| **Impresiones (millares)** | 16 | 32 | 48 |
| **Papel costo** | $1,001.00 | $1,139.60 | $2,140.60 |
| **Acabados costo** | $700.00 | $600.00 | $1,300.00 |
| **Encuadernación** | - | - | $500.00 |
| **Subtotal** | - | - | $26,277.50 |

---

## 📦 **Actualización de Modelos de Datos**

### **QuoteItem (actualizado)**
```typescript
interface QuoteItem {
  id: number;
  quote_id: number;
  item_type: string;  // 'plates', 'paper', 'printing', 'finishing', 'binding'
  section_type: string;  // 'cover', 'interior', null
  description: string;
  quantity: number;
  unit_cost: number;
  total_cost: number;
  metadata: {
    // NUEVOS CAMPOS PARA DETALLE TÉCNICO
    sheets_to_print?: number;    // Pliegos sin merma (ej: 4,000)
    sheets_to_buy?: number;      // Pliegos con merma (ej: 4,400)
    plates_count?: number;       // Número de planchas (ej: 8 portadas, 64 interiores)
    impressions_count?: number;  // Número de impresiones en millares (ej: 16 portadas, 32 interiores)
    paper_size?: string;         // Medida de hoja (ej: 61×90cm)
    paper_grammage?: number;     // Gramaje (ej: 130g, 300g)
    colors?: string;             // Configuración de colores (ej: 4/4, 4/0)
    change_number?: number;      // Número de cambio (tiro/retiro) (ej: 2)
    section?: string;            // 'cover' o 'interior'
    paper_type?: string;         // Tipo de papel (ej: 'Couche Brillante 130g')
    finishing_type?: string;     // Tipo de acabado (ej: 'Laminado Mate', 'UV Brillante')
    binding_type?: string;       // Tipo de encuadernación (ej: 'Engrapado', 'Hot-Melt')
  };
}
```

---

## 🚀 **Plan de Implementación Actualizado**

### **Fase 1: Backend - Detalle Técnico (2-3 horas)**

**Archivos a modificar:**

1. **Modelo QuoteItem** (`backend/app/models/quote_item.py`)
   - Agregar campos metadata para detalle técnico
   - Asegurar que metadata JSON almacene todos los campos técnicos

2. **Servicio de Cálculo** (`backend/app/services/calculation_service.py`)
   - Método `calculate_production_details()`
   - Calcular: planchas por sección (portada/interiores)
   - Calcular: pliegos a imprimir vs pliegos a comprar (con merma)
   - Calcular: impresiones agrupadas en millares (tiro/retiro)
   - Calcular: costos detallados de acabados por sección
   - Calcular: costos de encuadernación

3. **Endpoint** (`backend/app/routers/quotes.py`)
   - Modificar `POST /quotes/paginated` para incluir detalle técnico
   - Guardar datos en `metadata` de cada `QuoteItem`
   - Asegurar que el endpoint devuelva datos técnicos completos

### **Fase 2: Frontend - Pantalla de Detalle (3-4 horas)**

**Componentes a crear:**

1. **ProductionDetailPanel.tsx** (NUEVO)
   - Mostrar tabla de planchas (portadas vs interiores)
   - Mostrar tabla de pliegos (a imprimir vs a comprar con merma)
   - Mostrar tabla de impresiones (agrupadas en millares, tiro/retiro)
   - Mostrar resumen de acabados por sección
   - Mostrar costos de encuadernación
   - Mostrar resumen total de producción

2. **Actualizar QuoteResults.tsx**
   - Agregar sección "Detalle Técnico de Producción"
   - Integrar ProductionDetailPanel
   - Mostrar antes del desglose de costos financieros
   - Agregar botones para ver croquis y análisis

3. **Croquis de Layout (Opcional Fase 2)**
   - Componente visual para mostrar diagrama de impresión
   - Mostrar posición de páginas en el pliego
   - Mostrar eficiencia de layout

### **Fase 3: Pruebas y Validación (1-2 horas)**

**Tests a implementar:**

1. ✅ Cálculo correcto de planchas (portada vs interiores)
2. ✅ Cálculo correcto de pliegos (con/sin merma)
3. ✅ Cálculo correcto de impresiones (agrupadas en millares)
4. ✅ Visualización correcta en frontend
5. ✅ Integración con PDF (incluir detalle técnico en PDF)
6. ✅ Validación de datos técnicos en metadata

---

## 📅 **Cronograma Actualizado**

| Fase | Descripción | Tiempo Estimado |
|------|-------------|-----------------|
| 1 | Backend - Detalle técnico | 2-3 horas |
| 2 | Frontend - Pantalla detalle | 3-4 horas |
| 3 | Pruebas y ajustes | 1-2 horas |
| **Total** | | **6-9 horas** |

---

## 📦 **Archivos a Modificar/Crear**

### **Backend:**
- ✅ `backend/app/models/quote_item.py` (agregar campos metadata)
- ✅ `backend/app/services/calculation_service.py` (agregar método detalle técnico)
- ✅ `backend/app/routers/quotes.py` (modificar endpoint paginado)

### **Frontend:**
- ✅ `frontend/src/components/ProductionDetailPanel.tsx` (NUEVO)
- ✅ `frontend/src/pages/QuoteResults.tsx` (modificar para mostrar detalle)
- ✅ `frontend/src/components/LayoutSketch.tsx` (NUEVO - opcional)

### **Documentación:**
- ✅ `.memory-bank/operator-frontend-spec.md` (actualizado)
- ✅ `.memory-bank/tech-specs.md` (actualizar si es necesario)

---

## 📝 **Notas de Implementación**

### **Cálculo de Planchas:**
```python
# Fórmula: Número de planchas = Colores × Caras
# Portadas: 4 colores (CMYK) × 2 caras = 8 planchas
# Interiores: 4 colores (CMYK) × (páginas / 4) caras = planchas
```

### **Cálculo de Pliegos:**
```python
# Pliegos a imprimir = (Cantidad × Páginas) / Páginas por pliego
# Pliegos a comprar = Pliegos a imprimir × 1.10 (10% merma)
```

### **Cálculo de Impresiones (Millares):**
```python
# Millares = ceil(Pliegos a imprimir / 1000)
# Impresiones = Millares × Colores totales (ej: 4/4 = 8 colores)
# Costo = Impresiones × $250 (costo por millar por color)
```

### **Cambios (Tiro/Retiro):**
- Cada trabajo requiere 2 cambios: tiro y retiro
- Cada cambio implica parar la máquina, cambiar planchas, ajustar
- Los pliegos se dividen equitativamente entre cambios

---

## ✅ **Checklist de Validación**

Antes de pasar a producción, verificar:

- [ ] Backend calcula correctamente planchas por sección
- [ ] Backend calcula correctamente pliegos (con/sin merma)
- [ ] Backend calcula correctamente impresiones en millares
- [ ] Frontend muestra detalle técnico en formato claro
- [ ] Frontend distingue portadas vs interiores
- [ ] Frontend muestra costos de acabados por sección
- [ ] Frontend muestra costos de encuadernación
- [ ] PDF generado incluye detalle técnico
- [ ] Tests pasan para todos los cálculos
- [ ] Validación con operador (Luis) de que los datos son correctos

---

**Documentación actualizada con todos los detalles técnicos de producción confirmados por el operador.**
