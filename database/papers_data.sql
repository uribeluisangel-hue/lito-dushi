-- =============================================
-- BASE DE DATOS: PAPELES PARA COTIZADOR EDITORIAL
-- PROVEEDOR: PAPELESA
-- FECHA: 30 de enero de 2026
-- =============================================

-- Creación de tabla de papeles
DROP TABLE IF EXISTS papers CASCADE;

CREATE TABLE papers (
    id SERIAL PRIMARY KEY,
    code VARCHAR(50) UNIQUE NOT NULL,
    name VARCHAR(255) NOT NULL,
    type VARCHAR(100) NOT NULL,
    subtype VARCHAR(100),
    width_cm DECIMAL(5,2) NOT NULL,
    height_cm DECIMAL(5,2) NOT NULL,
    weight_gr INTEGER,
    thickness_pts DECIMAL(5,2),
    price_per_thousand DECIMAL(10,2) NOT NULL,
    price_per_sheet DECIMAL(10,4) NOT NULL,
    supplier VARCHAR(100) DEFAULT 'Papelesa',
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);

-- =============================================
-- INSERCIÓN DE PAPELES COUCHÉ (24 productos)
-- =============================================

-- Couché 57x87
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('COU-57X87-115B', 'Couché 57x87 115gr Brillante', 'couche', 'brillante', 57.0, 87.0, 115, 1213.00, 1.2130),
('COU-57X87-115M', 'Couché 57x87 115gr Mate', 'couche', 'mate', 57.0, 87.0, 115, 1293.00, 1.2930),
('COU-57X87-130B', 'Couché 57x87 130gr Brillante', 'couche', 'brillante', 57.0, 87.0, 130, 1372.00, 1.3720),
('COU-57X87-150B', 'Couché 57x87 150gr Brillante', 'couche', 'brillante', 57.0, 87.0, 150, 1693.00, 1.6930),
('COU-57X87-170B', 'Couché 57x87 170gr Brillante', 'couche', 'brillante', 57.0, 87.0, 170, 2012.00, 2.0120);

-- Couché 61x90
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('COU-61X90-115B', 'Couché 61x90 115gr Brillante', 'couche', 'brillante', 61.0, 90.0, 115, 1407.00, 1.4070),
('COU-61X90-115M', 'Couché 61x90 115gr Mate', 'couche', 'mate', 61.0, 90.0, 115, 1435.00, 1.4350),
('COU-61X90-130B', 'Couché 61x90 130gr Brillante', 'couche', 'brillante', 61.0, 90.0, 130, 1488.00, 1.4880),
('COU-61X90-130M', 'Couché 61x90 130gr Mate', 'couche', 'mate', 61.0, 90.0, 130, 1518.00, 1.5180),
('COU-61X90-150B', 'Couché 61x90 150gr Brillante', 'couche', 'brillante', 61.0, 90.0, 150, 1972.00, 1.9720),
('COU-61X90-170B', 'Couché 61x90 170gr Brillante', 'couche', 'brillante', 61.0, 90.0, 170, 2272.00, 2.2720);

-- Couché 70x95
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('COU-70X95-115B', 'Couché 70x95 115gr Brillante', 'couche', 'brillante', 70.0, 95.0, 115, 1537.00, 1.5370),
('COU-70X95-115M', 'Couché 70x95 115gr Mate', 'couche', 'mate', 70.0, 95.0, 115, 1737.00, 1.7370),
('COU-70X95-130B', 'Couché 70x95 130gr Brillante', 'couche', 'brillante', 70.0, 95.0, 130, 1627.00, 1.6270),
('COU-70X95-130M', 'Couché 70x95 130gr Mate', 'couche', 'mate', 70.0, 95.0, 130, 1839.00, 1.8390),
('COU-70X95-150B', 'Couché 70x95 150gr Brillante', 'couche', 'brillante', 70.0, 95.0, 150, 2387.00, 2.3870),
('COU-70X95-170B', 'Couché 70x95 170gr Brillante', 'couche', 'brillante', 70.0, 95.0, 170, 2753.00, 2.7530);

-- Couché 72x102
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('COU-72X102-115', 'Couché 72x102 115gr Brillante/Mate', 'couche', 'brillante', 72.0, 102.0, 115, 2032.00, 2.0320),
('COU-72X102-130', 'Couché 72x102 130gr Brillante', 'couche', 'brillante', 72.0, 102.0, 130, 2636.00, 2.6360),
('COU-72X102-150', 'Couché 72x102 150gr Brillante', 'couche', 'brillante', 72.0, 102.0, 150, 3041.00, 3.0410),
('COU-72X102-170', 'Couché 72x102 170gr Brillante', 'couche', 'brillante', 72.0, 102.0, 170, 3675.00, 3.6750);

-- =============================================
-- INSERCIÓN DE PAPELES BOND (12 productos)
-- =============================================

-- Bond Discovery (Blanco)
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('BND-57X87-75D', 'Bond Discovery 57x87 75gr', 'bond', 'blanco', 57.0, 87.0, 75, 899.00, 0.8990),
('BND-57X87-90D', 'Bond Discovery 57x87 90gr', 'bond', 'blanco', 57.0, 87.0, 90, 1078.00, 1.0780),
('BND-61X90-75D', 'Bond Discovery 61x90 75gr', 'bond', 'blanco', 61.0, 90.0, 75, 974.00, 0.9740),
('BND-61X90-90D', 'Bond Discovery 61x90 90gr', 'bond', 'blanco', 61.0, 90.0, 90, 1269.00, 1.2690),
('BND-70X95-75D', 'Bond Discovery 70x95 75gr', 'bond', 'blanco', 70.0, 95.0, 75, 1088.00, 1.0880),
('BND-70X95-90D', 'Bond Discovery 70x95 90gr', 'bond', 'blanco', 70.0, 95.0, 90, 1307.00, 1.3070);

-- Bond Ultra Blanco (AHU)
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('BND-57X87-75U', 'Bond Ultra Blanco 57x87 75gr', 'bond', 'blanco', 57.0, 87.0, 75, 1294.00, 1.2940),
('BND-61X90-75U', 'Bond Ultra Blanco 61x90 75gr', 'bond', 'blanco', 61.0, 90.0, 75, 1269.00, 1.2690),
('BND-70X95-75U', 'Bond Ultra Blanco 70x95 75gr', 'bond', 'blanco', 70.0, 95.0, 75, 1749.00, 1.7490);

-- Bond Cultural/Ahuesado
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet) VALUES
('BND-57X87-75C', 'Bond Cultural 57x87 75gr', 'bond', 'cultural', 57.0, 87.0, 75, 1893.00, 1.8930),
('BND-61X90-75C', 'Bond Cultural 61x90 75gr', 'bond', 'cultural', 61.0, 90.0, 75, 2098.00, 2.0980),
('BND-70X95-75C', 'Bond Cultural 70x95 75gr', 'bond', 'cultural', 70.0, 95.0, 75, 2560.00, 2.5600);

-- =============================================
-- INSERCIÓN DE CARTULINA MULTICAPA (15 productos)
-- =============================================

-- Multicapa Nordic 1C (Una Cara)
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, thickness_pts, price_per_thousand, price_per_sheet) VALUES
('MUL-89X124-12-1C', 'Multicapa 1C 89x124 12pts', 'multicapa', '1c', 89.0, 124.0, 12, 19656.00, 19.6560),
('MUL-89X124-14-1C', 'Multicapa 1C 89x124 14pts', 'multicapa', '1c', 89.0, 124.0, 14, 20646.00, 20.6460),
('MUL-89X124-16-1C', 'Multicapa 1C 89x124 16pts', 'multicapa', '1c', 89.0, 124.0, 16, 22726.00, 22.7260),
('MUL-89X124-18-1C', 'Multicapa 1C 89x124 18pts', 'multicapa', '1c', 89.0, 124.0, 18, 23343.00, 23.3430),
('MUL-89X124-20-1C', 'Multicapa 1C 89x124 20pts', 'multicapa', '1c', 89.0, 124.0, 20, 22726.00, 22.7260),
('MUL-89X124-22-1C', 'Multicapa 1C 89x124 22pts', 'multicapa', '1c', 89.0, 124.0, 22, 23343.00, 23.3430),
('MUL-89X124-24-1C', 'Multicapa 1C 89x124 24pts', 'multicapa', '1c', 89.0, 124.0, 24, 23343.00, 23.3430);

-- Multicapa Nordic 2C (Dos Caras)
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, thickness_pts, price_per_thousand, price_per_sheet) VALUES
('MUL-89X124-12-2C', 'Multicapa 2C 89x124 12pts', 'multicapa', '2c', 89.0, 124.0, 12, 19656.00, 19.6560),
('MUL-89X124-14-2C', 'Multicapa 2C 89x124 14pts', 'multicapa', '2c', 89.0, 124.0, 14, 20646.00, 20.6460),
('MUL-89X124-16-2C', 'Multicapa 2C 89x124 16pts', 'multicapa', '2c', 89.0, 124.0, 16, 22726.00, 22.7260),
('MUL-89X124-18-2C', 'Multicapa 2C 89x124 18pts', 'multicapa', '2c', 89.0, 124.0, 18, 23343.00, 23.3430),
('MUL-89X124-20-2C', 'Multicapa 2C 89x124 20pts', 'multicapa', '2c', 89.0, 124.0, 20, 22726.00, 22.7260),
('MUL-89X124-22-2C', 'Multicapa 2C 89x124 22pts', 'multicapa', '2c', 89.0, 124.0, 22, 23343.00, 23.3430),
('MUL-89X124-24-2C', 'Multicapa 2C 89x124 24pts', 'multicapa', '2c', 89.0, 124.0, 24, 23343.00, 23.3430);

-- Multicapa SBS
INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, thickness_pts, price_per_thousand, price_per_sheet) VALUES
('MUL-58X88-230-SBS', 'Multicapa SBS 58x88 230gr 12pts', 'multicapa', 'sbs', 58.0, 88.0, 230, 12, 3978.00, 3.9780),
('MUL-60X90-230-SBS', 'Multicapa SBS 60x90 230gr 12pts', 'multicapa', 'sbs', 60.0, 90.0, 230, 12, 4212.00, 4.2120),
('MUL-70X95-230-SBS', 'Multicapa SBS 70x95 230gr 12pts', 'multicapa', 'sbs', 70.0, 95.0, 230, 12, 5185.00, 5.1850);

-- =============================================
-- ÍNDICES PARA OPTIMIZACIÓN
-- =============================================

CREATE INDEX idx_papers_type ON papers(type);
CREATE INDEX idx_papers_subtype ON papers(subtype);
CREATE INDEX idx_papers_dimensions ON papers(width_cm, height_cm);
CREATE INDEX idx_papers_weight ON papers(weight_gr);
CREATE INDEX idx_papers_thickness ON papers(thickness_pts);
CREATE INDEX idx_papers_active ON papers(is_active);
CREATE INDEX idx_papers_code ON papers(code);

-- =============================================
-- FUNCIONES DE ACTUALIZACIÓN
-- =============================================

CREATE OR REPLACE FUNCTION update_paper_updated_at()
RETURNS TRIGGER AS $$
BEGIN
    NEW.updated_at = NOW();
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trigger_update_papers
    BEFORE UPDATE ON papers
    FOR EACH ROW
    EXECUTE FUNCTION update_paper_updated_at();

-- =============================================
-- COMENTARIOS
-- =============================================

COMMENT ON TABLE papers IS 'Catálogo de papeles para cotización editorial';
COMMENT ON COLUMN papers.code IS 'Código único del papel (formato: TIPO-MEDIDA-GRAMAJE-SUBTIPO)';
COMMENT ON COLUMN papers.type IS 'Tipo principal: couche, bond, multicapa';
COMMENT ON COLUMN papers.subtype IS 'Subtipo: brillante, mate, blanco, cultural, 1c, 2c, sbs';
COMMENT ON COLUMN papers.price_per_sheet IS 'Precio por pliego calculado: price_per_thousand / 1000';

-- =============================================
-- VERIFICACIÓN DE DATOS
-- =============================================

-- Total de papeles insertados
-- SELECT type, COUNT(*) as total FROM papers GROUP BY type ORDER BY type;

-- Ejemplo de consulta para cotización
-- SELECT * FROM papers 
-- WHERE type = 'couche' 
--   AND width_cm >= 57 
--   AND height_cm >= 87 
--   AND weight_gr >= 115
-- ORDER BY price_per_sheet ASC;

-- =============================================
-- FIN DEL SCRIPT
