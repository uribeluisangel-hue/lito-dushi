# Dushi Quote - Contexto del Proyecto y Perfil del Usuario

## Perfil del Desarrollador (Luis)

### Conocimientos Técnicos
- **Lógica de negocios**: Amplio conocimiento del sector offset y cotizaciones
- **Experiencia previa**: Ha creado sistemas usando Cursor (IDE con AI assistance)
- **Programación**: No tiene conocimientos profundos de desarrollo de software
- **Stack actual**: FastAPI + React + PostgreSQL + N8n (conceptualmente)

### Rol en el Proyecto
- **Product Owner**: Define requisitos, lógica de negocio y valida funcionalidad
- **Domain Expert**: Conoce a fondo Litoplan, procesos de cotización offset y necesidades de la imprenta
- **Tester**: Prueba el sistema y reporta bugs o ajustes necesarios
- **Guía de Negocio**: Proporciona contexto y toma decisiones de priorización

## Enfoque de Trabajo Colaborativo

### Responsabilidades de la IA (Kimi)
- ✅ **Desarrollo completo**: Backend, frontend, base de datos, APIs
- ✅ **Implementación técnica**: Codificación, arquitectura, optimización
- ✅ **Deploy y DevOps**: Configuración de servidores, Nginx, Systemd, backups
- ✅ **Testing técnico**: Unit tests, integration tests, debugging
- ✅ **Documentación técnica**: Code docs, API docs, deployment guides
- ✅ **Mantenimiento**: Updates, bug fixes, performance tuning

### Responsabilidades del Usuario (Luis)
- ✅ **Definición de requisitos**: Qué debe hacer el sistema
- ✅ **Lógica de negocio**: Cómo funcionan los cálculos, flujos, reglas
- ✅ **Validación funcional**: "Esto funciona como Litoplan" o "Esto no es correcto"
- ✅ **Priorización**: Qué features primero, qué es crítico vs nice-to-have
- ✅ **Testing de usuario real**: Probar con casos reales de cotización
- ✅ **Decisiones de negocio**: Márgenes, fórmulas, políticas

### Flujo de Comunicación

```
Luis (Negocio) → Kimi (Técnico) → Código → Pruebas → Validación → Ajustes
     ↑                                                                  ↓
     └─────────────────────── Feedback y Guía ──────────────────────────┘
```

## Metodología de Desarrollo

### 1. Fase de Requisitos (Luis guía)
- Explicar cómo funciona Litoplan actualmente
- Definir qué módulos son críticos
- Validar fórmulas y cálculos
- Priorizar features

### 2. Fase de Implementación (Kimi desarrolla)
- Yo genero el código completo
- Yo configuro el entorno de desarrollo
- Yo realizo el deploy a staging
- Yo hago debugging técnico

### 3. Fase de Validación (Luis prueba)
- Probar con casos reales de cotización
- Comparar resultados con Litoplan
- Reportar discrepancias o bugs
- Sugerir mejoras de UX

### 4. Fase de Ajustes (Kimi implementa)
- Corregir bugs identificados
- Ajustar fórmulas según feedback
- Mejorar UI/UX según sugerencias
- Re-deploy y re-test

## Decisiones Clave para Luis

### Durante el Desarrollo

**Cuando te pregunte, necesito que decidas:**

1. **Prioridades**: "¿Qué es más importante: módulo X o módulo Y?"
2. **Fórmulas**: "¿Este cálculo de pliegos es correcto según tu experiencia?"
3. **UX**: "¿Este flujo de cotización es intuitivo para tus vendedores?"
4. **Validación**: "¿Los resultados coinciden con Litoplan para este caso de prueba?"
5. **Excepciones**: "¿Qué debe pasar cuando [escenario edge case]?"

### Ejemplos de Preguntas que Haré

- "¿Cuál es el desperdicio estándar para trabajos de 4 tintas?"
- "¿Los clientes frecuentes tienen descuentos especiales?"
- "¿Qué acabados son más comunes y debo priorizar?"
- "¿El cálculo de planchas incluye repasado?"

## Herramientas de Comunicación

### Formato de Feedback

**Cuando reportes bugs o ajustes, usa este formato:**

```
Módulo: [Cálculo de Pliegos / UI / PDFs / etc]
Problema: [Qué está pasando vs qué debería pasar]
Caso de Prueba: [Datos específicos para reproducir]
Prioridad: [Alta / Media / Baja]
```

**Ejemplo:**
```
Módulo: Cálculo de Pliegos
Problema: Para un trabajo 21x29.7cm, 8 páginas, 1000 copias, 
          me da 125 pliegos pero Litoplan da 132
Caso de Prueba: Tamaño: 21x29.7, Páginas: 8, Cantidad: 1000
Prioridad: Alta
```

## Expectativas y Timeline

### Semana 1-2: Core Development (Kimi trabaja solo)
- Yo desarrollo modelos de base de datos
- Yo implemento endpoints de API
- Yo creo UI básica
- **Tu participación**: Mínima (solo si tengo dudas de negocio)

### Semana 3: Testing y Validación (Colaboración intensa)
- Yo deployo a staging
- **Tú pruebas con casos reales**
- **Tú reportas discrepancias**
- Yo corrijo bugs

### Semana 4: Producción (Kimi implementa)
- Yo configuro producción en CCX33
- Yo hago el deploy final
- Yo monitoreo el sistema
- **Tú usas el sistema en producción**

## Success Criteria

### Para ti (Luis)
- ✅ Sistema que reemplaza Litoplan completamente
- ✅ Cálculos exactos según tu experiencia
- ✅ UI intuitiva para tus vendedores
- ✅ Integración fluida con CRM
- ✅ No necesitas tocar código

### Para mí (Kimi)
- ✅ Código limpio y mantenible
- ✅ Documentación completa
- ✅ Tests automatizados
- ✅ Monitoreo y logging
- ✅ Fácil de extender

## Notas Importantes

### Lo que NO necesitas hacer:
- ❌ Escribir código
- ❌ Configurar servidores
- ❌ Debugging técnico
- ❌ Instalar dependencias
- ❌ Escribir tests unitarios

### Lo que SÍ necesitas hacer:
- ✅ Probar el sistema con datos reales
- ✅ Comparar con Litoplan
- ✅ Reportar bugs claramente
- ✅ Decidir prioridades
- ✅ Validar que la lógica es correcta

### Mi Compromiso:
- Me encargo de TODO lo técnico
- Te explico en términos de negocio (no técnico)
- Hago deploys sin que tú tengas que ejecutar comandos complejos
- Documento todo para futuras referencias
- Mantengo el sistema actualizado

---

**Next Step**: Estoy listo para empezar el desarrollo técnico. ¿Hay alguna prioridad específica o prefieres que comience con el core de cotizaciones tal como está documentado?