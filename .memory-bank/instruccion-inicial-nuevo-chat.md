# Instrucción Inicial para Nuevos Chats

## 🚀 Mensaje de Inicio Rápido

Al iniciar un nuevo chat, usa este mensaje exacto:

```
Lee .memory-bank/status-summary-corrected.md y continúa con [describe tu tarea específica aquí]
```

## 📋 Ejemplos de Inicio por Tipo de Tarea

### Para continuar desarrollo:
```
Lee .memory-bank/status-summary-corrected.md y continúa implementando [funcionalidad específica]. Revisa .memory-bank/ para contexto adicional.
```

### Para correcciones:
```
Lee .memory-bank/status-summary-corrected.md. Necesito corregir [problema específico]. Revisa el código actual y documentación en .memory-bank/.
```

### Para preguntas técnicas:
```
Lee .memory-bank/status-summary-corrected.md para contexto del proyecto Dushi Quote. Mi pregunta es: [tu pregunta]
```

## 🎯 Archivos Clave a Revisar

1. **Siempre leer primero:**
   - `.memory-bank/status-summary-corrected.md` - Estado actual del proyecto

2. **Según el tipo de tarea:**
   - **Correcciones**: `.memory-bank/correccion-*.md`
   - **Cálculos**: `.memory-bank/resumen-costos-actual.md`
   - **Planificación**: `.memory-bank/plan-correccion-*.md`
   - **Workflow**: `.memory-bank/chat-optimization.md`

3. **Código relevante:**
   - `backend/app/services/calculation_service.py` - Lógica de cálculos
   - `backend/tests/test_runner.py` - Tests
   - `frontend/src/components/ProductionDetailPanel.tsx` - UI

## 🔧 Configuración Recomendada de Modelos (OpenRouter)

```json
{
  "architect": "moonshot-ai/kimi-k2-thinking",
  "code": "deepseek/deepseek-coder:33b",
  "debug": "deepseek/deepseek-coder",
  "ask": "nousresearch/hermes-3-llama-3.1-70b",
  "orchestrator": "moonshot-ai/kimi-k2-thinking"
}
```

## ⚡ Cuándo Iniciar Nuevo Chat

- Mensajes > 25-30 intercambios
- Cambio de tema principal
- Nuevo día de trabajo
- Si notas pérdida de contexto

## 📝 Estado Actual del Proyecto (Resumen)

**Dushi Quote - Sistema de Cotización Litográfica**

✅ **Implementado:**
- Cálculo de planchas (4 portada + 16 interior)
- Cálculo de impresiones por pliego (8.0 millares, $8,000)
- API de producción funcionando
- Panel de detalles de producción en frontend
- Tests: 6/6 pasando
- Chat Manager para gestión de sesiones

⏳ **Pendiente:**
- Integración de precios de papel (PDF analizado)
- Posibles más correcciones según validación
- Deploy a staging/producción

## 🎬 Comando Rápido de Inicio

Copia y pega esto al iniciar chat:

```
Lee .memory-bank/status-summary-corrected.md. Continuamos con Dushi Quote. [TU TAREA AQUÍ]
```

---

**Última actualización:** 2026-02-08
**Sesión anterior:** Corrección 2 de impresiones completada, Chat Manager implementado
