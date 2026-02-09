# Contexto del Producto: Módulo de Cotización Editorial para Imprenta

## 🎯 Visión General
Desarrollar un módulo de cotización para artes gráficas que replique y mejore las funcionalidades clave del software legacy LitoPlan, específicamente para impresos paginados (libros, revistas, catálogos) y volantes/flyers.

## 📋 Alcance del Producto

### **Módulos Incluidos**
- ✅ **Impresos Paginados**: Libros, revistas, catálogos
- ✅ **Volantes/Flyers**: Impresos de una o varias páginas
- ❌ **Cajas Plegadizas**: Excluidas según requerimiento
- ❌ **Gran Formato**: Excluido según requerimiento

### **Funcionalidades Clave**
1. **Cálculo de Imposiciones (Montajes)**: Distribución óptima de páginas en pliegos
2. **Optimización de Combinaciones**: Evaluar múltiples combinaciones máquina/papel para mínimo costo
3. **Gestión de Tintas**: Cálculo de consumo y costos
4. **Cálculo de Planchas y Arranques**: Costos fijos de preparación
5. **Desperdicios Configurables**: Mínimo 150 pliegos/cara + 10% cuando aplica
6. **Múltiples Cantidades**: Cotizar hasta 6 cantidades diferentes en una sola cotización
7. **Diferenciación de Costos**: Fijos vs variables, materiales vs mano de obra
8. **Tiro/Retiro**: Optimización usando mismas planchas para ambas caras cuando es posible

## 🏭 Contexto de Negocio

### **Proceso de Cotización Actual (Legacy)**
- Software: LitoPlan (desarrollado en Visual Basic, MS-Access)
- Limitaciones: Legacy, Windows-only, interfaz anticuada
- Necesidad: Modernizar con tecnologías web y API REST

### **Necesidades del Negocio**
- Precisión en cálculos de costos para márgenes de utilidad
- Velocidad en generación de cotizaciones
- Flexibilidad en configuración de precios
- Integración con sistema ERP existente
- Acceso desde múltiples dispositivos

## 👥 Usuarios Objetivo

1. **Cotizadores/Vendedores**: Usuarios principales que generan presupuestos
2. **Administradores**: Configuran listas de precios y parámetros
3. **Gerencia**: Revisan reportes y analíticas de cotizaciones

## 📊 Métricas de Éxito

- **Precisión**: Cálculos dentro de ±2% vs LitoPlan legacy
- **Velocidad**: Generación de cotización en <3 segundos
- **Usabilidad**: Reducción de tiempo de cotización en 30%
- **Integración**: API REST compatible con ERP existente

## 🔗 Integraciones

### **Sistema ERP Existente**
- **Tecnología**: Python/FastAPI, React, PostgreSQL
- **Infraestructura**: VPS Hetzner
- **Método**: API REST + biblioteca de cálculo

### **Fase 1: Servidor Local**
- Desarrollo y pruebas en entorno local
- Validación de cálculos contra LitoPlan

### **Fase 2: Integración Cloud**
- Despliegue en VPS Hetzner
- Integración con ERP mediante API

## 📦 Requisitos de Datos

### **Listas de Precios Configurables**
1. **Papeles**: Tipo, gramaje, medida, precio por millar → convertir a precio por pliego
2. **Tintas**: Un solo tipo (no diferenciar texto/fondo/policromía)
3. **Prensas**: Una sola prensa configurada
4. **Productos**: Acabados por producto (alce, pliegue, corte, costura, etc.)
5. **Acabados**: Troquelado, laminado, barniz, etc.

### **Parámetros Fijos**
- **Prensa**: 72x102 cm (papel), área de impresión 68x98 cm
- **Merma**: Mínimo 150 pliegos/cara, 10% cuando supera este mínimo
- **Medianiles**: 6 mm (0.6 cm)
- **Guías de corte**: 1 cm
- **Pinza**: 2 cm

## 🎯 Diferenciadores vs LitoPlan Legacy

1. **Interfaz Web Moderna**: React en lugar de Windows Forms
2. **API REST**: Integración fácil con otros sistemas
3. **Base de Datos PostgreSQL**: Mejor rendimiento y escalabilidad
4. **Algoritmos Optimizados**: Cálculo más rápido de imposiciones
5. **Configuración Simplificada**: Una prensa, un tipo de tinta
6. **Cálculo Inteligente**: Selección automática de tamaño de pliego más eficiente

## 📅 Roadmap Inicial

### **Fase 1: MVP Local**
- Diseño de base de datos
- API REST básica (cotización simple)
- Interfaz React para cotización
- Importación de listas de precios

### **Fase 2: Funcionalidades Completas**
- Cálculo de imposiciones con optimización
- Tiro/retiro
- Múltiples cantidades
- Reportes e impresión

### **Fase 3: Integración Cloud**
- API para ERP
- Autenticación y autorización
- Multi-usuario
- Historial de cotizaciones

---

**Última actualización**: 2026-02-09
**Versión**: 1.0
**Estado**: En análisis y diseño