# Litoplan Analysis for Dushi Quote

## 1. ¿Qué es Litoplan?

**Litoplan** es un software de cotización offset para imprentas desarrollado como aplicación de escritorio para Windows.

- **Versión**: Litoplan 2020/2021
- **Plataforma**: Aplicación de escritorio Windows
- **Función principal**: Cálculo de costos de impresión offset
- **Mercado objetivo**: Imprentas comerciales en México y Latinoamérica

El software está diseñado para ayudar a las imprentas a calcular precios de manera precisa para trabajos de impresión offset, considerando múltiples variables como tamaño, cantidad, tipo de papel, máquinas disponibles y acabados.

## 2. Estructura de Módulos

### Comparativa: Litoplan vs Dushi Quote

| Módulo Litoplan | ¿Usar en Dushi? | Notas |
|-----------------|-----------------|-------|
| **Offset tradicional** | ✅ Sí | Core de Dushi Quote - Funcionalidad principal |
| **Cajas (corrugado)** | ❌ No | Fuera de scope - Dushi se enfoca solo en offset |
| **Plotter/Gran formato** | ❌ No | Fuera de scope - No es parte del core business |
| **Acabados** | ✅ Sí | Subset específico - Solo acabados comunes en offset |
| **Inventario papel** | ❌ No | Sobre pedido siempre - Dushi no maneja inventario |

### Módulos a Implementar en Dushi Quote

1. **Cotización Offset (Core)**
   - Cálculo de pliegos y tiraje
   - Selección de máquinas
   - Configuración de parámetros de impresión

2. **Acabados (Subset)**
   - Barniz
   - Plastificado
   - Encuadernación básica
   - Troquelado
   - Plegado

## 3. Flujo de Trabajo Litoplan

### Paso a Paso del Proceso de Cotización

```mermaid
flowchart TD
    A[Inicio: Especificaciones del Trabajo] --> B[Selección de Máquina]
    B --> C[Cálculo de Pliegos y Tiraje]
    C --> D[Selección de Papel]
    D --> E[Configuración de Acabados]
    E --> F[Resultados y Opciones]
    F --> G[Generar Cotización]
```

#### 1. Especificaciones del Trabajo
- Tamaño final del producto (cerrado y abierto)
- Número de páginas
- Cantidad de copias
- Colores (tinta)
- Tipo de producto (libro, folleto, carta, etc.)

#### 2. Selección de Máquina
- Elegir máquina según tamaño máximo de papel
- Considerar velocidad y capacidad
- Verificar disponibilidad

#### 3. Cálculo de Pliegos y Tiraje
- Determinar tamaño de pliego óptimo
- Calcular número de páginas por pliego
- Calcular tiraje total considerando desperdicio
- Fórmula: `Tiraje = (Cantidad × Páginas) / (Páginas por pliego) + Desperdicio`

#### 4. Selección de Papel
- Tipo de papel (offset, bond, couché, etc.)
- Gramaje
- Tamaño de hoja
- Costo por kilogramo o por resma

#### 5. Acabados
- Seleccionar acabados requeridos
- Configurar parámetros (lados, área, etc.)
- Calcular costos adicionales

#### 6. Resultados y Opciones
- Mostrar desglose de costos
- Opciones alternativas (diferentes papeles, cantidades)
- Comparativa de precios

## 4. Fórmulas y Lógica Clave

### Cálculo de Pliegos por Tamaño

```
Páginas por pliego = (Área máquina) / (Área página final)

Donde:
- Área máquina = 68cm × 98cm (SpeedMaster 72×102cm)
- Área página final = ancho × alto (en cm)
```

### Estructura de Costos

```
Costo Total = Costo Papel + Costo Planas + Costo Impresión + Costo Acabados + Margen

Componentes:
1. Costo Papel = (Kilos necesarios × Precio kg) + Desperdicio
2. Costo Planas = Número planas × Precio unitario
3. Costo Impresión = Tiraje × Costo por impresión
4. Costo Acabados = Σ(Cada acabado)
5. Margen = Porcentaje configurado sobre costo total
```

### Márgenes y Desperdicios Estándar

- **Desperdicio de papel**: 3-5% (según tipo de trabajo)
- **Desperdicio de impresión**: 50-100 hojas (según complejidad)
- **Márgenes estándar**: 
  - Papel: 15-25%
  - Impresión: 30-40%
  - Acabados: 40-50%

### Factores de Cálculo Específicos

- **Tamaño mínimo de tiraje**: 500 hojas
- **Costo base de planchas**: $X por plancha (según proveedor)
- **Velocidad de impresión**: 8,000-12,000 hojas/hora
- **Tiempo de preparación**: 30-45 minutos por trabajo

## 5. Diferencias Dushi vs Litoplan

### Arquitectura Tecnológica

| Aspecto | Litoplan | Dushi Quote |
|---------|----------|-------------|
| **Plataforma** | Desktop Windows | Web/API |
| **Acceso** | Local/individual | Multiusuario/remoto |
| **Base de datos** | Local (probablemente Access/DBF) | PostgreSQL en VPS |
| **Stack** | Desconocido (probablemente VB/Delphi) | FastAPI + React |

### Funcionalidad y UX

| Característica | Litoplan | Dushi Quote |
|----------------|----------|-------------|
| **Selección papel** | Secuencial (una opción) | Múltiples opciones simultáneas |
| **Integraciones** | Standalone | CRM + N8n workflows |
| **Módulos** | Offset + Cajas + Plotter | Solo Offset + Acabados |
| **Interfaz** | Windows Forms | Web moderna (React) |

### Ventajas de Dushi Quote

1. **Acceso remoto**: Disponible desde cualquier dispositivo con navegador
2. **Colaboración**: Múltiples usuarios simultáneos
3. **Integración**: Conecta con CRM y otros sistemas via API
4. **Escalabilidad**: Arquitectura moderna y mantenible
5. **Actualizaciones**: Despliegue continuo sin instalaciones
6. **Análisis**: Reportes y métricas en tiempo real

### Limitaciones de Litoplan a Considerar

1. **Dependencia Windows**: Requiere licencias y mantenimiento
2. **Datos locales**: Riesgo de pérdida de información
3. **Sin integración**: Datos aislados del resto del negocio
4. **Interfaz anticuada**: Curva de aprendizaje para nuevos usuarios
5. **Mantenimiento**: Actualizaciones manuales y soporte limitado

## 6. Contexto de Negocio Dushi

### Empresa
- **Nombre**: Dushi
- **Tipo**: Imprenta digital en México
- **Especialidad**: Impresión offset comercial

### Equipamiento
- **Máquina principal**: SpeedMaster 72×102cm
- **Área útil**: 68×98cm
- **Capacidad**: Impresión offset de alta calidad

### Equipo de Desarrollo
- **Dueño**: Luis
- **Perfil**: Desarrolla software con IA sin conocimientos profundos de programación
- **Enfoque**: Automatización y eficiencia operativa

### Stack Tecnológico
- **Backend**: FastAPI (Python)
- **Frontend**: React
- **Base de datos**: PostgreSQL
- **Workflows**: N8n
- **Infraestructura**:
  - Producción: VPS Hetzner
  - Desarrollo: Mac local

### Requisitos Específicos
- Cotizaciones rápidas y precisas
- Múltiples opciones de papel simultáneas
- Integración con sistema CRM existente
- Acceso desde cualquier dispositivo
- Mantenimiento mínimo y actualizaciones automáticas

---

**Nota**: Este documento sirve como base para el desarrollo de Dushi Quote. La información sobre Litoplan se basa en la versión 2020/2021 y puede requerir actualizaciones según cambios en el software original.