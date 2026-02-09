# 📊 RESUMEN DE COSTOS - Production Details System

**Fecha:** 2026-02-08
**Estado:** Después de Corrección 1 (Placas)
**Propósito:** Revisar desglose completo para identificar siguiente corrección

---

## **EJEMPLO: 2,000 Revistas, 16 Páginas, 4/4**

### **📄 1. PLACAS (PLANCHAS) - ✅ CORREGIDO**

**Cálculo:**
- **Portadas:** 4 placas (CMYK)
- **Interiores:** 16 páginas = 2 pliegos × 8 placas = 16 placas
- **Total Placas:** 20 placas

**Costo (YA CORRECTO EN CÓDIGO):**
- Costo por placa: **$300.00 MXN** (línea 60 de calculation_service.py)
- **Total Placas:** 20 × $300 = **$6,000.00 MXN**

**Nota técnica:** Placas cobradas UNA SOLA VEZ, sin importar millares

---

### **🎨 2. IMPRESIONES**

**Cálculo actual:**
- Hojas a imprimir: 32,000 (2,000 revistas × 16 páginas)
- Colores: 4/4 (4 colores frente + 4 colores reverso)
- **Total impresiones:** 32,000 × 8 = 256,000 impresiones
- **En miles:** 256.0 miles

**Costo actual (placeholder):**
- Costo por mil: $50.00 MXN (estándar)
- **Total Impresiones:** 256.0 × $50 = **$12,800.00 MXN**

**Pregunta para revisar:**
- ¿El cálculo de millares es correcto?
- ¿El costo por mil necesita ajuste?
- ¿Hay escala de precios por volumen?

---

### **🔄 3. CAMBIOS DE PLANCHA**

**Cálculo actual:**
- Cambios cada: 5,000 hojas
- Total cambios: ceil(32,000 / 5,000) × 8 colores = 52 cambios
- Costo por cambio: $50.00 MXN
- **Total Cambios:** 52 × $50 = **$2,600.00 MXN**

**Pregunta para revisar:**
- ¿La frecuencia de 5,000 hojas es correcta?
- ¿El costo por cambio es correcto?
- ¿Los cambios se calculan correctamente?

---

### **📊 4. RESUMEN DE COSTOS**

| Componente | Cantidad | Costo Unitario | Subtotal |
|------------|----------|----------------|----------|
| **Placas** | 20 placas | $300.00 | $6,000.00 |
| **Impresiones** | 256.0 miles | $50.00 | $12,800.00 |
| **Cambios** | 52 cambios | $50.00 | $2,600.00 |
| **SUBTOTAL** | | | **$16,400.00** |

**Nota:** Este es el desglose técnico. Los márgenes y precios finales se calculan por separado.

---

## **🎯 PRÓXIMOS PASOS PARA REVISAR**

### **Preguntas clave:**

1. **Impresiones:**
   - ¿El cálculo de 256.0 miles es correcto?
   - ¿Necesitamos escala de precios (descuento por volumen)?
   - ¿El costo por mil ($50) es correcto?

2. **Cambios:**
   - ¿La frecuencia de 5,000 hojas es correcta?
   - ¿El costo por cambio ($50) es correcto?
   - ¿Los cambios se calculan bien (52)?

3. **Papel:**
   - ¿El cálculo de hojas necesarias es correcto?
   - ¿El porcentaje de desperdicio (5%) es correcto?

4. **Acabados:**
   - ¿Los costos de barniz/plastificado están bien?
   - ¿Los costos de encuadernación son correctos?

5. **Márgenes:**
   - ¿Los márgenes por componente son correctos?
   - ¿El margen general es adecuado?

---

## **📋 INFORMACIÓN TÉCNICA PARA REVISAR**

**Datos del ejemplo:**
- Cantidad: 2,000 revistas
- Páginas: 16 (4 portada + 12 interiores)
- Tamaño: Carta (21×29.7cm)
- Papel: 61×90cm pliego
- Colores: 4/4
- Acabado: Engrapado

**Cálculos técnicos:**
- Hojas a imprimir: 32,000
- Hojas a comprar: 33,600 (con 5% desperdicio)
- Pliegos necesarios: 2 (para interiores)

---

## **📝 NOTAS PARA REVISIÓN**

**Componentes ya corregidos:**
- ✅ Placas (Corrección 1)

**Componentes pendientes de revisión:**
- ⏳ Impresiones (cálculo de millares)
- ⏳ Cambios de plancha (frecuencia y costo)
- ⏳ Papel (desperdicio y costos)
- ⏳ Acabados (barniz, plastificado, encuadernación)
- ⏳ Márgenes (porcentajes de ganancia)

---

**¿Qué componente necesitas revisar/corregir ahora?**