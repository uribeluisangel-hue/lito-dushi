# Contexto Activo del Desarrollo

## 🎯 Objetivo Inmediato
Diseñar y desarrollar el módulo de cotización editorial para impresos paginados y volantes, replicando la lógica de LitoPlan con simplificaciones específicas.

## 📋 Tareas en Progreso

### **Fase: Análisis y Diseño**
- [x] Analizar manual de LitoPlan (47 páginas)
- [x] Identificar conceptos clave de impresión editorial
- [x] Clarificar requisitos específicos con usuario
- [x] Crear Memory Bank del proyecto
- [ ] Diseñar esquema de base de datos
- [ ] Definir endpoints de API REST
- [ ] Crear mockups de interfaz React

## 🔍 Contexto Técnico Actual

### **Especificaciones Confirmadas**
- **Prensa única**: 72x102 cm (papel), área de impresión 68x98 cm
- **Cálculo de papel**: Precio por pliego (convertir de precio por millar en PDF)
- **Merma**: Mínimo 150 pliegos/cara, luego 10% si supera el mínimo
- **Medianiles**: 6 mm (0.6 cm)
- **Guías de corte**: 1 cm
- **Pinza**: 2 cm
- **Tintas**: Un solo tipo (no diferenciar texto/fondo/policromía)
- **Productos**: Libros, revistas, catálogos, volantes, flyers

### **Stack Tecnológico Confirmado**
- **Backend**: Python + FastAPI
- **Frontend**: React
- **Base de datos**: PostgreSQL
- **Infraestructura**: Local → VPS Hetzner (integración con ERP)

## 📝 Decisiones Recientes

### **Decisiones de Arquitectura**
1. **API REST + Biblioteca**: En lugar de solo API, crear biblioteca Python para cálculos que pueda usarse independientemente
2. **Una sola prensa**: Simplificar configuración eliminando múltiples máquinas
3. **Precio por pliego**: Convertir desde precio por millar en lugar de manejar múltiples unidades
4. **Merma escalonada**: 150 pliegos/cara mínimo, luego 10% (más complejo que LitoPlan)

### **Decisiones de Funcionalidad**
1. **Excluir cajas plegadizas**: Fuera del alcance según requerimiento
2. **Excluir gran formato**: Fuera del alcance según requerimiento
3. **Un solo tipo de tinta**: Simplificar cálculo de tintas
4. **Optimización automática**: Seleccionar tamaño de pliego más eficiente automáticamente

## 🚧 Bloqueos y Dependencias

### **Bloqueos Actuales**
- [ ] **PDF de precios de papel**: Necesario para diseñar estructura de importación
- [ ] **Confirmación de fórmula de merma**: Validar lógica de "máximo entre mínimo y porcentaje"

### **Dependencias**
- Acceso al PDF de listas de precios de papel
- Confirmación final de parámetros de medianiles/pinza
- Definición de acabados por producto

## 💡 Próximos Pasos Inmediatos

1. **Obtener PDF de precios**: Importar y analizar estructura
2. **Diseñar base de datos**: Crear esquema SQL para PostgreSQL
3. **Definir API**: Endpoints para cotización y configuración
4. **Crear algoritmos**: Implementar cálculo de imposiciones y optimización

## 🔄 Estado de la Conversación

**Última interacción**: Usuario confirmó especificaciones técnicas y solicitó actualizar Memory Bank.

**Próxima acción**: Esperando PDF de precios de papel para continuar con diseño detallado.

---

**Última actualización**: 2026-02-09
**Versión**: 1.0
**Estado**: En análisis y diseño