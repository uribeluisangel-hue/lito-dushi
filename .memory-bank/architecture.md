# Dushi Quote - Arquitectura del Sistema

## 1. Modelo de Datos

### Entidades Principales

```mermaid
erDiagram
    CUSTOMER ||--o{ QUOTE : solicita
    QUOTE ||--|{ QUOTE_ITEM : contiene
    QUOTE ||--|| MACHINE : usa
    QUOTE ||--o{ PAPER_OPTION : evalua
    QUOTE_ITEM ||--o{ FINISHING : requiere
    PAPER ||--o{ PAPER_OPTION : es_opcion
    MACHINE ||--o{ QUOTE : soporta
    
    CUSTOMER {
        int id PK
        string name
        string email
        string phone
        string rfc
        string crm_id
        datetime created_at
        datetime updated_at
    }
    
    QUOTE {
        int id PK
        int customer_id FK
        int machine_id FK
        string status
        string title
        int quantity
        int pages
        float final_width
        float final_height
        string colors
        datetime delivery_date
        datetime created_at
        datetime updated_at
    }
    
    QUOTE_ITEM {
        int id PK
        int quote_id FK
        string item_type
        string description
        int quantity
        float unit_cost
        float total_cost
        json metadata
    }
    
    MACHINE {
        int id PK
        string name
        string model
        float max_width
        float max_height
        float usable_width
        float usable_height
        float speed_per_hour
        float setup_time
        float hourly_rate
        boolean is_active
    }
    
    PAPER {
        int id PK
        string name
        string type
        float grammage
        float width
        float height
        float cost_per_kg
        float cost_per_ream
        string supplier
        boolean is_active
    }
    
    PAPER_OPTION {
        int id PK
        int quote_id FK
        int paper_id FK
        int sheets_needed
        float total_weight
        float paper_cost
        float waste_percentage
        boolean is_optimal
    }
    
    FINISHING {
        int id PK
        string name
        string type
        string description
        float unit_cost
        string calculation_type
        json parameters
        boolean is_active
    }
```

### Tablas de Configuración

- **margins**: Porcentajes de margen por tipo de costo
- **waste_rates**: Porcentajes de desperdicio según tipo de trabajo
- **plate_costs**: Costos de planchas por tamaño y proveedor
- **suppliers**: Información de proveedores de papel y materiales

## 2. Flujo de Cotización

### Proceso Completo: Input a PDF

```mermaid
flowchart TD
    A[Input: Especificaciones del Trabajo] --> B[Validación de Datos]
    B --> C{Cálculo de Pliegos}
    C --> D[Generar Opciones de Papel]
    D --> E[Calcular Costos por Opción]
    E --> F{Aplicar Acabados}
    F --> G[Calcular Márgenes y Totales]
    G --> H[Generar PDF de Cotización]
    H --> I[Guardar en CRM]
    
    subgraph "Cálculo de Pliegos"
        C1[Área útil máquina: 68x98cm]
        C2[Área página final]
        C3[Páginas por pliego = floor(Área máquina / Área página)]
        C4[Tiraje = (Cantidad × Páginas) / Páginas por pliego]
        C5[Aplicar desperdicio: Tiraje × 1.05]
    end
    
    subgraph "Opciones de Papel"
        D1[Filtrar papeles compatibles]
        D2[Calcular hojas necesarias]
        D3[Calcular peso total]
        D4[Calcular costo por opción]
        D5[Marcar opción óptima]
    end
    
    subgraph "Cálculo de Costos"
        E1[Costo Papel: Peso × Precio kg]
        E2[Costo Planas: Número × Precio unitario]
        E3[Costo Impresión: Tiraje × Costo por hoja]
        E4[Costo Acabados: Σ costos individuales]
        E5[Costo Total = Suma de componentes]
    end
```

### Detalle del Flujo

#### Paso 1: Input del Usuario
- Tamaño final (ancho × alto en cm)
- Número de páginas
- Cantidad de copias
- Colores (ej: 4/4, 4/0)
- Fecha de entrega
- Tipo de producto

#### Paso 2: Cálculo de Pliegos
```python
# Área útil de la máquina SpeedMaster
MACHINE_USABLE_AREA = 68 * 98  # 6664 cm²

# Cálculo de páginas por pliego
pages_per_sheet = floor(MACHINE_USABLE_AREA / (final_width * final_height))

# Tiraje con desperdicio
total_sheets = ceil((quantity * pages) / pages_per_sheet)
waste_sheets = ceil(total_sheets * 0.05)  # 5% desperdicio
final_sheets = total_sheets + waste_sheets
```

#### Paso 3: Generación de Opciones de Papel
Para cada tipo de papel compatible:
- Calcular hojas necesarias por tamaño de hoja
- Calcular peso total en kilogramos
- Calcular costo total de papel
- Determinar opción óptima (mejor relación calidad-precio)

#### Paso 4: Cálculo de Costos Detallados
- **Papel**: Basado en peso y precio por kg
- **Planas**: Número de planas × costo unitario
- **Impresión**: Tiraje × costo por impresión
- **Acabados**: Costo variable según tipo y cantidad
- **Márgenes**: Porcentajes configurables por tipo

#### Paso 5: Generación de PDF
- Plantilla con branding de Dushi
- Desglose detallado de costos
- Opciones alternativas
- Términos y condiciones
- Validez de la cotización

## 3. API Design

### Endpoints Principales

#### Cotizaciones
```
POST   /api/v1/quotes              # Crear nueva cotización
GET    /api/v1/quotes              # Listar cotizaciones
GET    /api/v1/quotes/{id}         # Obtener cotización específica
PUT    /api/v1/quotes/{id}         # Actualizar cotización
DELETE /api/v1/quotes/{id}         # Eliminar cotización
POST   /api/v1/quotes/{id}/calculate # Recalcular cotización
POST   /api/v1/quotes/{id}/pdf     # Generar PDF
```

#### Clientes
```
GET    /api/v1/customers           # Listar clientes
POST   /api/v1/customers           # Crear cliente
GET    /api/v1/customers/{id}      # Obtener cliente
PUT    /api/v1/customers/{id}      # Actualizar cliente
GET    /api/v1/customers/{id}/quotes # Cotizaciones del cliente
```

#### Configuración
```
GET    /api/v1/machines            # Listar máquinas
POST   /api/v1/machines            # Crear máquina
GET    /api/v1/papers              # Listar tipos de papel
POST   /api/v1/papers              # Crear tipo de papel
GET    /api/v1/finishings          # Listar acabados
POST   /api/v1/finishings          # Crear acabado
GET    /api/v1/margins             # Obtener márgenes configurados
PUT    /api/v1/margins             # Actualizar márgenes
```

#### Cálculos
```
POST   /api/v1/calculate/sheets    # Calcular pliegos necesarios
POST   /api/v1/calculate/paper-options # Generar opciones de papel
POST   /api/v1/calculate/costs     # Calcular costos detallados
```

### Estructura de Request/Response

#### Crear Cotización
```json
// POST /api/v1/quotes
{
  "customer_id": 123,
  "title": "Folletos promocionales",
  "quantity": 1000,
  "pages": 8,
  "final_width": 21.0,
  "final_height": 29.7,
  "colors": "4/4",
  "delivery_date": "2024-02-15",
  "machine_id": 1
}

// Response
{
  "id": 456,
  "status": "draft",
  "calculated_at": "2024-02-08T10:30:00Z",
  "total_cost": 12500.50,
  "paper_options": [...],
  "cost_breakdown": {...}
}
```

## 4. Frontend Structure

### Componentes Principales

```
src/
├── components/
│   ├── quotes/
│   │   ├── QuoteForm.tsx          # Formulario de nueva cotización
│   │   ├── QuoteList.tsx          # Lista de cotizaciones
│   │   ├── QuoteDetail.tsx        # Detalle de cotización
│   │   ├── QuoteCalculator.tsx    # Componente de cálculo
│   │   └── QuotePDF.tsx           # Vista previa PDF
│   ├── customers/
│   │   ├── CustomerForm.tsx
│   │   ├── CustomerList.tsx
│   │   └── CustomerSelector.tsx
│   ├── config/
│   │   ├── MachineForm.tsx
│   │   ├── PaperForm.tsx
│   │   └── FinishingForm.tsx
│   └── common/
│       ├── Layout.tsx
│       ├── Header.tsx
│       └── Sidebar.tsx
├── pages/
│   ├── Dashboard.tsx
│   ├── Quotes.tsx
│   ├── Customers.tsx
│   └── Settings.tsx
├── hooks/
│   ├── useQuotes.ts
│   ├── useCustomers.ts
│   └── useCalculation.ts
├── services/
│   ├── api.ts
│   └── pdfGenerator.ts
└── types/
    └── index.ts
```

### Flujo de Navegación

```mermaid
flowchart TD
    Dashboard --> NuevaCotizacion
    Dashboard --> ListaCotizaciones
    Dashboard --> Clientes
    Dashboard --> Configuracion
    
    NuevaCotizacion --> Formulario
    Formulario --> Calculadora
    Calculadora --> Resultados
    Resultados --> VistaPDF
    VistaPDF --> GuardarCRM
    
    ListaCotizaciones --> DetalleCotizacion
    DetalleCotizacion --> Editar
    DetalleCotizacion --> GenerarPDF
    DetalleCotizacion --> Clonar
```

### Componentes Clave

#### QuoteForm.tsx
- Inputs para especificaciones del trabajo
- Selector de cliente
- Selector de máquina
- Campos: tamaño, páginas, cantidad, colores

#### QuoteCalculator.tsx
- Muestra cálculo en tiempo real
- Lista opciones de papel
- Desglose de costos
- Indicador de opción óptima

#### QuotePDF.tsx
- Vista previa del PDF
- Botón de descarga
- Integración con API de generación

#### CustomerSelector.tsx
- Búsqueda de clientes
- Creación rápida de nuevo cliente
- Integración con CRM

## 5. Integraciones

### Dushi 5.5 CRM

#### Sincronización de Clientes
```mermaid
sequenceDiagram
    participant DQ as Dushi Quote
    participant CRM as Dushi 5.5 CRM
    participant N8n as N8n Workflow
    
    DQ->>N8n: Nuevo cliente creado
    N8n->>CRM: POST /api/customers
    CRM-->>N8n: Customer ID
    N8n-->>DQ: Actualizar crm_id
    
    CRM->>N8n: Cliente actualizado (webhook)
    N8n->>DQ: PUT /api/customers/{id}
```

#### Flujo de Cotización a CRM
```
1. Cotización aprobada en Dushi Quote
2. Webhook envía datos a N8n
3. N8n transforma datos al formato CRM
4. N8n crea oportunidad en CRM
5. CRM responde con ID de oportunidad
6. N8n actualiza cotización con CRM ID
```

#### Endpoints de Integración
```
POST   /api/v1/crm/sync-customer   # Sincronizar cliente con CRM
POST   /api/v1/crm/push-quote      # Enviar cotización a CRM
GET    /api/v1/crm/customer/{id}   # Obtener datos del CRM
```

### N8n Workflows

#### Workflow 1: Sincronización de Clientes
- **Trigger**: Cliente creado/actualizado en Dushi Quote
- **Actions**: 
  - Transformar datos
  - Enviar a CRM
  - Actualizar ID de referencia

#### Workflow 2: Cotización a Oportunidad
- **Trigger**: Cotización aprobada
- **Actions**:
  - Calcular totales
  - Formatear descripción
  - Crear oportunidad en CRM
  - Asignar vendedor
  - Notificar por email

#### Workflow 3: Actualización de Precios
- **Trigger**: Actualización de costos en Dushi Quote
- **Actions**:
  - Notificar administradores
  - Actualizar catálogo en CRM si aplica
  - Registrar cambio en log

### Configuración de Integración

```json
{
  "crm": {
    "base_url": "https://dushi-crm.com/api",
    "api_key": "${CRM_API_KEY}",
    "webhook_secret": "${CRM_WEBHOOK_SECRET}",
    "sync_interval": "15m"
  },
  "n8n": {
    "base_url": "https://n8n.dushi.com",
    "webhook_url": "${N8N_WEBHOOK_URL}",
    "api_key": "${N8N_API_KEY}"
  }
}
```

### Seguridad
- API keys en variables de entorno
- Webhook signatures para verificación
- Rate limiting en endpoints de integración
- Logs de auditoría para todas las sincronizaciones

---

**Nota**: Esta arquitectura está diseñada para ser escalable y mantenible, permitiendo futuras expansiones como módulos adicionales o integraciones con otros sistemas.