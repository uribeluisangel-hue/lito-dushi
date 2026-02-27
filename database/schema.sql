-- =============================================
-- ESQUEMA DE BASE DE DATOS: LITHO - COTIZADOR DE IMPRENTA
-- =============================================

-- Tabla de Prensas/Máquinas de impresión
CREATE TABLE IF NOT EXISTS presses (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    max_width_cm DECIMAL(6,2) NOT NULL,
    max_height_cm DECIMAL(6,2) NOT NULL,
    print_width_cm DECIMAL(6,2) NOT NULL,
    print_height_cm DECIMAL(6,2) NOT NULL,
    grip_cm DECIMAL(4,2) DEFAULT 2.0,
    gutter_cm DECIMAL(4,2) DEFAULT 0.6,
    cut_guide_cm DECIMAL(4,2) DEFAULT 1.0,
    colors INT NOT NULL DEFAULT 4,
    price_per_thousand DECIMAL(10,2) NOT NULL,
    price_per_hour DECIMAL(10,2),
    sheets_per_hour INT DEFAULT 8000,
    min_waste_sheets INT DEFAULT 150,
    waste_percentage DECIMAL(5,4) DEFAULT 0.10,
    plate_price DECIMAL(10,2) DEFAULT 300.0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Papeles (ya existe papers_data.sql, agregamos columnas adicionales)
ALTER TABLE papers ADD COLUMN IF NOT EXISTS absorption_code INT DEFAULT 1;
ALTER TABLE papers ADD COLUMN IF NOT EXISTS is_adhesive BOOLEAN DEFAULT FALSE;
ALTER TABLE papers ADD COLUMN IF NOT EXISTS is_active BOOLEAN DEFAULT TRUE;
ALTER TABLE papers ADD COLUMN IF NOT EXISTS created_at TIMESTAMP DEFAULT NOW();
ALTER TABLE papers ADD COLUMN IF NOT EXISTS updated_at TIMESTAMP DEFAULT NOW();

-- Tabla de Tintas
CREATE TABLE IF NOT EXISTS inks (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price_per_kg DECIMAL(10,2) NOT NULL,
    consumption_kg_per_thousand DECIMAL(8,4) NOT NULL,
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Tipos de Productos
CREATE TABLE IF NOT EXISTS product_types (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(50) NOT NULL,
    description TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Acabados por Producto
CREATE TABLE IF NOT EXISTS product_finishings (
    id SERIAL PRIMARY KEY,
    product_type_id INT REFERENCES product_types(id) ON DELETE CASCADE,
    name VARCHAR(100) NOT NULL,
    billing_unit VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    price_per_hour DECIMAL(10,2),
    units_per_hour INT,
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_fixed_cost BOOLEAN DEFAULT FALSE,
    is_material BOOLEAN DEFAULT FALSE,
    sort_order INT DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Laminados/Barnices
CREATE TABLE IF NOT EXISTS laminates (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    billing_unit VARCHAR(50) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    minimum_cost DECIMAL(10,2) DEFAULT 0,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Clientes
CREATE TABLE IF NOT EXISTS clients (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    company VARCHAR(255),
    email VARCHAR(255),
    phone VARCHAR(50),
    address TEXT,
    notes TEXT,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Cotizaciones (cabecera)
CREATE TABLE IF NOT EXISTS quotes (
    id SERIAL PRIMARY KEY,
    quote_number VARCHAR(20) UNIQUE NOT NULL,
    client_id INT REFERENCES clients(id),
    reference VARCHAR(255),
    status VARCHAR(20) DEFAULT 'draft',
    notes TEXT,
    utility_percentage DECIMAL(5,2) DEFAULT 0,
    commission_percentage DECIMAL(5,2) DEFAULT 0,
    subtotal DECIMAL(12,2) DEFAULT 0,
    total DECIMAL(12,2) DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Renglones de Cotización
CREATE TABLE IF NOT EXISTS quote_items (
    id SERIAL PRIMARY KEY,
    quote_id INT REFERENCES quotes(id) ON DELETE CASCADE,
    sort_order INT DEFAULT 0,
    
    -- Especificaciones del trabajo
    product_type_id INT REFERENCES product_types(id),
    paper_id INT REFERENCES papers(id),
    press_id INT REFERENCES presses(id),
    ink_id INT REFERENCES inks(id),
    laminate_id INT REFERENCES laminates(id),
    
    quantity INT NOT NULL,
    pages INT NOT NULL,
    width_cm DECIMAL(6,2) NOT NULL,
    height_cm DECIMAL(6,2) NOT NULL,
    colors_front INT NOT NULL DEFAULT 4,
    colors_back INT NOT NULL DEFAULT 0,
    is_vuelta_bandera BOOLEAN DEFAULT FALSE,
    
    -- Resultados del cálculo
    units_per_sheet INT,
    num_forms INT,
    sheets_needed INT,
    waste_sheets INT,
    total_sheets INT,
    total_plates INT,
    total_press_passes INT,
    
    -- Costos
    cost_papel DECIMAL(12,2) DEFAULT 0,
    cost_plates DECIMAL(12,2) DEFAULT 0,
    cost_press DECIMAL(12,2) DEFAULT 0,
    cost_ink DECIMAL(12,2) DEFAULT 0,
    cost_finishings DECIMAL(12,2) DEFAULT 0,
    cost_laminate DECIMAL(12,2) DEFAULT 0,
    subtotal DECIMAL(12,2) DEFAULT 0,
    total DECIMAL(12,2) DEFAULT 0,
    unit_price DECIMAL(12,4) DEFAULT 0,
    
    -- Datos de imposición en JSON
    imposition_data JSONB,
    
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- Tabla de Líneas de Costo Detalladas
CREATE TABLE IF NOT EXISTS quote_cost_lines (
    id SERIAL PRIMARY KEY,
    quote_item_id INT REFERENCES quote_items(id) ON DELETE CASCADE,
    formula VARCHAR(50),
    name VARCHAR(255) NOT NULL,
    quantity DECIMAL(12,4),
    unit_price DECIMAL(12,4),
    total DECIMAL(12,2),
    is_fixed BOOLEAN DEFAULT FALSE,
    is_material BOOLEAN DEFAULT FALSE,
    sort_order INT DEFAULT 0,
    created_at TIMESTAMP DEFAULT NOW()
);

-- Índices para mejorar rendimiento
CREATE INDEX IF NOT EXISTS idx_quotes_client_id ON quotes(client_id);
CREATE INDEX IF NOT EXISTS idx_quotes_status ON quotes(status);
CREATE INDEX IF NOT EXISTS idx_quotes_created_at ON quotes(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_quote_items_quote_id ON quote_items(quote_id);
CREATE INDEX IF NOT EXISTS idx_papers_type ON papers(type);
CREATE INDEX IF NOT EXISTS idx_papers_weight ON papers(weight_gr);
CREATE INDEX IF NOT EXISTS idx_product_finishings_product_type ON product_finishings(product_type_id);

-- Función para actualizar updated_at automáticamente
CREATE OR REPLACE FUNCTION update_updated_at_column()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ language 'plpgsql';

-- Triggers para updated_at automático
CREATE TRIGGER update_presses_updated_at BEFORE UPDATE ON presses
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_papers_updated_at BEFORE UPDATE ON papers
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_inks_updated_at BEFORE UPDATE ON inks
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_product_types_updated_at BEFORE UPDATE ON product_types
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_product_finishings_updated_at BEFORE UPDATE ON product_finishings
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_laminates_updated_at BEFORE UPDATE ON laminates
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_clients_updated_at BEFORE UPDATE ON clients
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_quotes_updated_at BEFORE UPDATE ON quotes
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();
CREATE TRIGGER update_quote_items_updated_at BEFORE UPDATE ON quote_items
    FOR EACH ROW EXECUTE FUNCTION update_updated_at_column();