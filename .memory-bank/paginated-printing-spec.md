# Especificación Técnica - Impresos Paginados (Libros/Revistas)

**Fecha:** 2026-02-08
**Versión:** 1.0
**Estado:** Especificación para Implementación

## 📋 Resumen

Implementar soporte para cotización de impresos paginados (libros, revistas, catálogos) con selección independiente de:
- **Papel** para portada (cover) e interiores (text)
- **Acabados** para portada e interiores
- **Encuadernación** (4 tipos disponibles)

## 🎯 Requisitos Funcionales

### 1. **Selección de Papel por Sección**

**Portada (Cover):**
- Cartulina SBS (300g, 350g) - Recomendado
- Couche Brillante (200g, 250g)
- Opciones premium con acabados

**Interiores (Text):**
- Bond Discovery (75g, 90g, 100g) - Recomendado
- Couche Mate (115g, 150g)
- Opciones económicas

### 2. **Selección de Acabados por Sección**

**Portada (Premium):**
- Laminado Brillante/Mate
- Barniz UV a Registro
- Estampado Dorado/Plata
- Soft Touch

**Interiores (Estándar):**
- Barniz UV Brillante/Mate
- Sin acabado

### 3. **Tipos de Encuadernación**

1. **Engrapado** (Saddle Stitch) - Para revistas delgadas
2. **Hot-Melt** (Rustico Pegado) - Para libros estándar
3. **Wire-O** (Metal) - Para cuadernos/calendarios
4. **Pasta Dura** (Hardcover) - Para libros de lujo

## 🔧 Implementación Backend

### **Paso 1: Actualizar Modelo `QuoteItem`**

**Archivo:** `backend/app/models/quote_item.py`

```python
# Agregar campo para identificar sección
section_type = Column(String(20))  # 'cover', 'interior', NULL (para items generales)
```

**Migración:**
```sql
ALTER TABLE quote_items ADD COLUMN section_type VARCHAR(20);
CREATE INDEX idx_quote_items_section ON quote_items(section_type);
```

### **Paso 2: Crear Nuevo Endpoint para Impresos Paginados**

**Archivo:** `backend/app/routers/quotes.py`

```python
class PaginatedQuoteCreate(BaseModel):
    customer_id: int
    title: str
    quantity: int
    pages: int
    final_width: float
    final_height: float
    colors: str
    # Portada
    cover_paper_id: int
    cover_finishings: List[int] = []
    # Interiores
    interior_paper_id: int
    interior_finishings: List[int] = []
    # Encuadernación
    binding_type: str
    # Opcional
    delivery_date: Optional[str] = None
    machine_id: Optional[int] = None

@router.post("/paginated", response_model=QuoteResponse)
async def create_paginated_quote(quote: PaginatedQuoteCreate, db: Session = Depends(get_db)):
    """Create quote for paginated print job (books, magazines)"""
    # 1. Crear cotización base
    db_quote = Quote(...)
    db.add(db_quote)
    db.commit()
    db.refresh(db_quote)
    
    # 2. Calcular layout (igual para ambas secciones)
    sheet_layout = calculation_service.calculate_sheet_layout(...)
    
    # 3. Calcular costos de Portada
    cover_paper = db.query(Paper).get(quote.cover_paper_id)
    cover_paper_option = calculation_service.calculate_paper_options(...)
    cover_costs = calculation_service.calculate_costs(
        paper_option=cover_paper_option,
        colors=quote.colors,
        sheets_needed=sheet_layout.final_sheets,
        sheets_to_print=sheet_layout.sheets_per_signature,
        selected_finishings=cover_finishings
    )
    
    # 4. Calcular costos de Interiores
    interior_paper = db.query(Paper).get(quote.interior_paper_id)
    interior_paper_option = calculation_service.calculate_paper_options(...)
    interior_costs = calculation_service.calculate_costs(
        paper_option=interior_paper_option,
        colors=quote.colors,
        sheets_needed=sheet_layout.final_sheets,
        sheets_to_print=sheet_layout.sheets_per_signature,
        selected_finishings=interior_finishings
    )
    
    # 5. Calcular costo de encuadernación
    binding_cost = calculate_binding_cost(
        binding_type=quote.binding_type,
        quantity=quote.quantity
    )
    
    # 6. Guardar items con section_type
    save_quote_items(db, db_quote.id, cover_costs, 'cover')
    save_quote_items(db, db_quote.id, interior_costs, 'interior')
    save_binding_item(db, db_quote.id, binding_cost, quote.binding_type)
    
    return db_quote
```

### **Paso 3: Modificar Servicio de Cálculo**

**Archivo:** `backend/app/services/calculation_service.py`

```python
def calculate_paginated_quote(
    self,
    cover_paper_id: int,
    interior_paper_id: int,
    quantity: int,
    colors: str,
    sheets_needed: int,
    sheets_to_print: int,
    cover_finishings: List[Dict] = None,
    interior_finishings: List[Dict] = None
) -> Dict[str, CostBreakdown]:
    """Calculate costs for paginated job (cover + interior)"""
    
    # Calculate cover costs
    cover_paper_option = self.calculate_paper_options(...)
    cover_costs = self.calculate_costs(
        paper_option=cover_paper_option,
        colors=colors,
        sheets_needed=sheets_needed,
        sheets_to_print=sheets_to_print,
        selected_finishings=cover_finishings
    )
    
    # Calculate interior costs
    interior_paper_option = self.calculate_paper_options(...)
    interior_costs = self.calculate_costs(
        paper_option=interior_paper_option,
        colors=colors,
        sheets_needed=sheets_needed,
        sheets_to_print=sheets_to_print,
        selected_finishings=interior_finishings
    )
    
    return {
        'cover': cover_costs,
        'interior': interior_costs
    }
```

## 🎨 Implementación Frontend

### **Paso 1: Crear Componente `QuoteFormPaginated.tsx`**

**Archivo:** `frontend/src/pages/QuoteFormPaginated.tsx`

```typescript
interface PaginatedQuoteForm {
  // Información básica
  customer_id: number;
  title: string;
  quantity: number;
  pages: number;
  final_width: number;
  final_height: number;
  colors: string;
  
  // Portada
  cover_paper_id: number;
  cover_finishings: number[];
  
  // Interiores
  interior_paper_id: number;
  interior_finishings: number[];
  
  // Encuadernación
  binding_type: string;
}

const QuoteFormPaginated: React.FC = () => {
  return (
    <form>
      {/* Sección 1: Información Básica */}
      <Section title="Información del Trabajo">
        <CustomerSelect />
        <TextField name="title" label="Título del Libro/Revista" />
        <Grid container spacing={2}>
          <Grid item xs={6}>
            <TextField name="quantity" label="Cantidad de Copias" type="number" />
          </Grid>
          <Grid item xs={6}>
            <TextField name="pages" label="Número de Páginas" type="number" />
          </Grid>
        </Grid>
      </Section>
      
      {/* Sección 2: Portada */}
      <Section title="Portada (Cover)">
        <Alert severity="info">
          Recomendado: Cartulina SBS 300g-350g con acabados premium
        </Alert>
        <PaperSelect 
          name="cover_paper_id" 
          label="Papel para Portada"
          filterTypes={['cartulina', 'couche']}
          filterGrammages={[200, 250, 300, 350]}
        />
        <FinishingSelect
          name="cover_finishings"
          label="Acabados para Portada"
          multiple
          options={[
            { id: 1, name: 'Laminado Brillante', price: 0.35 },
            { id: 2, name: 'Barniz UV a Registro', price: 0.35 },
            { id: 3, name: 'Estampado Dorado', price: 1.20 }
          ]}
        />
      </Section>
      
      {/* Sección 3: Interiores */}
      <Section title="Interiores (Text)">
        <Alert severity="info">
          Recomendado: Bond Discovery 90g-100g para mejor lectura
        </Alert>
        <PaperSelect 
          name="interior_paper_id" 
          label="Papel para Interiores"
          filterTypes={['bond']}
          filterGrammages={[75, 90, 100, 115]}
        />
        <FinishingSelect
          name="interior_finishings"
          label="Acabados para Interiores"
          multiple
          options={[
            { id: 4, name: 'Barniz UV Brillante', price: 0.15 }
          ]}
        />
      </Section>
      
      {/* Sección 4: Encuadernación */}
      <Section title="Encuadernación">
        <BindingSelect
          name="binding_type"
          label="Tipo de Encuadernación"
          options={[
            { value: 'saddle-stitch', name: 'Engrapado', price: 0.25 },
            { value: 'hot-melt', name: 'Hot-Melt (Rustico)', price: 0.65 },
            { value: 'wire-o', name: 'Wire-O', price: 1.50 },
            { value: 'hardcover', name: 'Pasta Dura', price: 3.50 }
          ]}
        />
      </Section>
      
      <Button type="submit" variant="contained" color="primary">
        Calcular Cotización
      </Button>
    </form>
  );
};
```

### **Paso 2: Actualizar Hooks de React Query**

**Archivo:** `frontend/src/hooks/useQuotes.ts`

```typescript
export interface PaginatedQuoteCreate {
  customer_id: number;
  title: string;
  quantity: number;
  pages: number;
  final_width: number;
  final_height: number;
  colors: string;
  cover_paper_id: number;
  cover_finishings: number[];
  interior_paper_id: number;
  interior_finishings: number[];
  binding_type: string;
}

export const useCreatePaginatedQuote = () => {
  return useMutation({
    mutationFn: async (data: PaginatedQuoteCreate) => {
      const response = await api.post('/quotes/paginated', data);
      return response.data;
    },
  });
};
```

### **Paso 3: Actualizar Pantalla de Resultados**

**Archivo:** `frontend/src/pages/QuoteResults.tsx`

```typescript
const QuoteResultsPaginated: React.FC = () => {
  return (
    <Box>
      {/* Desglose por secciones */}
      <Grid container spacing={3}>
        <Grid item xs={12} md={6}>
          <Card>
            <CardHeader title="Portada" avatar={<BookCoverIcon />} />
            <CardContent>
              <Typography>Papel: {quote.cover_paper_name}</Typography>
              <Typography>Acabados: {quote.cover_finishings_names}</Typography>
              <Typography>Costo: ${quote.cover_cost}</Typography>
            </CardContent>
          </Card>
        </Grid>
        
        <Grid item xs={12} md={6}>
          <Card>
            <CardHeader title="Interiores" avatar={<BookPagesIcon />} />
            <CardContent>
              <Typography>Papel: {quote.interior_paper_name}</Typography>
              <Typography>Acabados: {quote.interior_finishings_names}</Typography>
              <Typography>Costo: ${quote.interior_cost}</Typography>
            </CardContent>
          </Card>
        </Grid>
      </Grid>
      
      {/* Encuadernación */}
      <Card sx={{ mt: 3 }}>
        <CardHeader title="Encuadernación" />
        <CardContent>
          <Typography>Tipo: {quote.binding_type_name}</Typography>
          <Typography>Costo: ${quote.binding_cost}</Typography>
        </CardContent>
      </Card>
      
      {/* Total */}
      <Paper sx={{ mt: 3, p: 3, textAlign: 'center' }}>
        <Typography variant="h4" color="primary">
          Total: ${quote.total_cost}
        </Typography>
      </Paper>
    </Box>
  );
};
```

## 📊 Estructura de Datos en Base de Datos

### **Tabla `quote_items` (actualizada)**

```sql
CREATE TABLE quote_items (
    id SERIAL PRIMARY KEY,
    quote_id INTEGER REFERENCES quotes(id),
    item_type VARCHAR(50),  -- 'paper', 'plates', 'printing', 'finishing', 'binding'
    section_type VARCHAR(20),  -- 'cover', 'interior', NULL (general)
    description VARCHAR(500),
    quantity INTEGER NOT NULL,
    unit_cost FLOAT NOT NULL,
    total_cost FLOAT NOT NULL,
    metadata TEXT  -- JSON string
);

-- Índices
CREATE INDEX idx_quote_items_section ON quote_items(section_type);
CREATE INDEX idx_quote_items_type ON quote_items(item_type);
```

### **Ejemplo de datos guardados:**

```sql
-- Portada
INSERT INTO quote_items (quote_id, item_type, section_type, description, quantity, unit_cost, total_cost) VALUES
(123, 'paper', 'cover', 'Cartulina SBS 300g 1C', 5500, 0.455, 2502.50),
(123, 'finishing', 'cover', 'Laminado Brillante', 5500, 0.35, 1925.00),
(123, 'finishing', 'cover', 'Barniz UV Registro', 5500, 0.35, 1925.00);

-- Interiores
INSERT INTO quote_items (quote_id, item_type, section_type, description, quantity, unit_cost, total_cost) VALUES
(123, 'paper', 'interior', 'Bond Discovery 90g', 5500, 0.13, 715.00),
(123, 'finishing', 'interior', 'Barniz UV Brillante', 5500, 0.15, 825.00);

-- General (no section_type)
INSERT INTO quote_items (quote_id, item_type, description, quantity, unit_cost, total_cost) VALUES
(123, 'plates', 'Placas 4/4 CMYK', 1, 9600.00, 9600.00),
(123, 'printing', 'Impresión 4/4', 5000, 1.00, 10000.00),
(123, 'binding', 'Encuadernación Hot-Melt', 1000, 0.65, 650.00);
```

## 🚀 Plan de Implementación

### **Fase 1: Backend (2-3 horas)**
- [ ] Actualizar modelo `QuoteItem`
- [ ] Crear migración de base de datos
- [ ] Crear endpoint `/quotes/paginated`
- [ ] Modificar servicio de cálculo
- [ ] Actualizar generación de PDF para mostrar desglose

### **Fase 2: Frontend (3-4 horas)**
- [ ] Crear componente `QuoteFormPaginated.tsx`
- [ ] Actualizar hooks de React Query
- [ ] Modificar `QuoteResults.tsx` para mostrar desglose
- [ ] Agregar navegación al nuevo formulario

### **Fase 3: Testing (1-2 horas)**
- [ ] Crear tests para endpoint `/quotes/paginated`
- [ ] Probar flujo completo con diferentes combinaciones
- [ ] Validar cálculos manuales

## 💡 Ejemplos de Uso

### **Ejemplo 1: Libro de 100 páginas**
```
Portada: Cartulina SBS 300g + Laminado Mate + UV Registro
Interiores: Bond Discovery 90g + Barniz UV
Encuadernación: Hot-Melt
Cantidad: 500 copias
```

### **Ejemplo 2: Revista de 50 páginas**
```
Portada: Couche Brillante 200g + Laminado Brillante
Interiores: Bond Discovery 75g (sin acabado)
Encuadernación: Engrapado
Cantidad: 1,000 copias
```

### **Ejemplo 3: Catálogo de Lujo**
```
Portada: Cartulina SBS 350g + Soft Touch + Estampado Dorado
Interiores: Couche Mate 150g + Barniz UV
Encuadernación: Pasta Dura
Cantidad: 200 copias
```

## 📌 Notas Técnicas

### **Validaciones Importantes:**
1. **Gramaje mínimo para portada:** 200g (recomendado 300g+)
2. **Gramaje máximo para interiores:** 150g (para mejor lectura)
3. **Páginas múltiplo de 4:** Para engrapado y hot-melt
4. **Wire-O:** Puede ser cualquier número de páginas
5. **Pasta dura:** Requiere hojas de refuerzo

### **Cálculos Especiales:**
- **Portada:** Siempre 4 páginas (frente y vuelta)
- **Interiores:** Total de páginas - 4 (portada)
- **Encuadernación:** Costo por copia, no por pliego

## 🎉 Resultado Esperado

Después de la implementación, los usuarios podrán:

1. **Seleccionar independientemente** papel y acabados para portada e interiores
2. **Ver desglose detallado** en resultados (costo por sección)
3. **Generar PDF** con especificaciones completas
4. **Cotizar libros, revistas, catálogos** con precisión
5. **Optimizar costos** eligiendo materiales adecuados por sección

---

**Estimado de Tiempo Total:** 6-9 horas de desarrollo
**Prioridad:** Alta (permite cotizar libros/revistas, producto principal)
**Dependencias:** Sistema base ya está completo
