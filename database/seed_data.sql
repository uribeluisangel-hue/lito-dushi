-- =============================================
-- DATOS INICIALES (SEED) - CONFIGURACIÓN BASE
-- =============================================

-- =============================================
-- PRENSAS
-- =============================================
INSERT INTO presses (
    name, max_width_cm, max_height_cm, print_width_cm, print_height_cm,
    grip_cm, gutter_cm, cut_guide_cm, colors, price_per_thousand,
    sheets_per_hour, min_waste_sheets, waste_percentage, plate_price
) VALUES (
    'Heidelberg Speedmaster 72x102',
    72.0, 102.0,
    68.0, 98.0,
    2.0, 0.6, 1.0,
    4,
    4500.00,  -- Precio por millar de tiros
    8000,     -- 8000 pliegos por hora
    150,      -- Mínimo 150 pliegos de merma por cara
    0.10,     -- 10% adicional
    300.00    -- $300 MXN por plancha
) ON CONFLICT DO NOTHING;

-- =============================================
-- TINTAS
-- =============================================
INSERT INTO inks (name, price_per_kg, consumption_kg_per_thousand, minimum_cost)
VALUES 
    ('Tinta Policromía CMYK', 320.00, 1.0, 500.00),
    ('Tinta Negro Texto', 180.00, 0.5, 300.00)
ON CONFLICT DO NOTHING;

-- =============================================
-- TIPOS DE PRODUCTOS
-- =============================================
INSERT INTO product_types (name, category, description) VALUES
    ('Volante', 'flyer', 'Impreso de una página o simple'),
    ('Flyer Doble', 'flyer', 'Flyer con doble cara'),
    ('Revista', 'paginated', 'Publicación paginada grapada'),
    ('Libro', 'paginated', 'Publicación encuadernada'),
    ('Catálogo', 'paginated', 'Catálogo de productos'),
    ('Tarjeta', 'card', 'Tarjetas de presentación')
ON CONFLICT DO NOTHING;

-- =============================================
-- ACABADOS POR PRODUCTO
-- =============================================
-- Volante
INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Alce', 'per_copy', 0.15, FALSE, FALSE, 1
FROM product_types pt WHERE pt.name = 'Volante'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Pliegue', 'per_copy', 0.20, FALSE, FALSE, 2
FROM product_types pt WHERE pt.name = 'Volante'
ON CONFLICT DO NOTHING;

-- Revista
INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Alce Revista', 'per_copy', 0.25, FALSE, FALSE, 1
FROM product_types pt WHERE pt.name = 'Revista'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Pliegue Revista', 'per_copy', 0.30, FALSE, FALSE, 2
FROM product_types pt WHERE pt.name = 'Revista'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Costura', 'per_copy', 0.80, FALSE, FALSE, 3
FROM product_types pt WHERE pt.name = 'Revista'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Refile', 'per_copy', 0.10, FALSE, FALSE, 4
FROM product_types pt WHERE pt.name = 'Revista'
ON CONFLICT DO NOTHING;

-- Libro
INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Alce Libro', 'per_copy', 0.20, FALSE, FALSE, 1
FROM product_types pt WHERE pt.name = 'Libro'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Pliegue Libro', 'per_copy', 0.25, FALSE, FALSE, 2
FROM product_types pt WHERE pt.name = 'Libro'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Fresado', 'per_copy', 0.15, FALSE, FALSE, 3
FROM product_types pt WHERE pt.name = 'Libro'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Encuadernación', 'per_copy', 2.50, FALSE, FALSE, 4
FROM product_types pt WHERE pt.name = 'Libro'
ON CONFLICT DO NOTHING;

-- Catálogo
INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Alce Catálogo', 'per_copy', 0.25, FALSE, FALSE, 1
FROM product_types pt WHERE pt.name = 'Catálogo'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Pliegue Catálogo', 'per_copy', 0.30, FALSE, FALSE, 2
FROM product_types pt WHERE pt.name = 'Catálogo'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Grapado', 'per_copy', 0.15, FALSE, FALSE, 3
FROM product_types pt WHERE pt.name = 'Catálogo'
ON CONFLICT DO NOTHING;

-- Tarjeta
INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Corte', 'per_copy', 0.10, FALSE, FALSE, 1
FROM product_types pt WHERE pt.name = 'Tarjeta'
ON CONFLICT DO NOTHING;

INSERT INTO product_finishings (product_type_id, name, billing_unit, price, is_fixed_cost, is_material, sort_order)
SELECT pt.id, 'Redondeado', 'per_copy', 0.15, FALSE, FALSE, 2
FROM product_types pt WHERE pt.name = 'Tarjeta'
ON CONFLICT DO NOTHING;

-- =============================================
-- LAMINADOS
-- =============================================
INSERT INTO laminates (name, billing_unit, price, minimum_cost) VALUES
    ('Plastificado Brillante', 'per_sqm', 8.50, 150.00),
    ('Plastificado Mate', 'per_sqm', 9.50, 150.00),
    ('Barniz UV', 'per_sqm', 12.00, 200.00),
    ('Barniz Acuoso', 'per_sqm', 6.00, 100.00)
ON CONFLICT DO NOTHING;

-- =============================================
-- CLIENTE DE EJEMPLO
-- =============================================
INSERT INTO clients (name, company, email, phone) VALUES
    ('Cliente Demo', 'Empresa Demo S.A. de C.V.', 'demo@ejemplo.com', '55 1234 5678')
ON CONFLICT DO NOTHING;