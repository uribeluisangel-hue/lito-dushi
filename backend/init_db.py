#!/usr/bin/env python3
"""
Script para inicializar la base de datos SQLite para desarrollo local.
Ejecutar: python init_db.py
"""

import sys
import os

# Agregar el directorio backend al path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sqlalchemy import text
from app.database import engine, Base
from app.models import Press, Paper, Ink, ProductType, ProductFinishing, Laminate, Quote, QuoteItem
from app.config import get_settings

def init_db():
    """Inicializa la base de datos con las tablas y datos iniciales."""
    settings = get_settings()
    print(f"📦 Inicializando base de datos: {settings.database_url}")
    
    # Crear todas las tablas
    print("📋 Creando tablas...")
    Base.metadata.create_all(bind=engine)
    print("✅ Tablas creadas")
    
    # Conexión para inserts
    with engine.connect() as conn:
        # Limpiar datos existentes para recargar con datos actualizados
        print("🗑️ Limpiando datos existentes...")
        conn.execute(text("DELETE FROM papers"))
        conn.execute(text("DELETE FROM presses"))
        conn.execute(text("DELETE FROM inks"))
        conn.execute(text("DELETE FROM product_types"))
        conn.execute(text("DELETE FROM laminates"))
        conn.commit()
        
        # Insertar Prensa
        print("🖨️ Insertando prensa...")
        conn.execute(text("""
            INSERT INTO presses (
                name, max_width_cm, max_height_cm, print_width_cm, print_height_cm,
                grip_cm, gutter_cm, cut_guide_cm, colors, price_per_thousand,
                sheets_per_hour, min_waste_sheets, waste_percentage, plate_price, is_active
            ) VALUES (
                'Heidelberg Speedmaster 72x102',
                72.0, 102.0,
                68.0, 98.0,
                2.0, 0.6, 1.0,
                4,
                4500.00,
                8000,
                150,
                0.10,
                300.00,
                TRUE
            )
        """))
        
        # Insertar Tintas
        print("🎨 Insertando tintas...")
        conn.execute(text("""
            INSERT INTO inks (name, price_per_kg, consumption_kg_per_thousand, minimum_cost, is_active)
            VALUES
                ('Tinta Policromía CMYK', 320.00, 1.0, 500.00, TRUE),
                ('Tinta Negro Texto', 180.00, 0.5, 300.00, TRUE)
        """))
        
        # Insertar Tipos de Productos
        print("📄 Insertando tipos de productos...")
        conn.execute(text("""
            INSERT INTO product_types (name, category, description) VALUES
                ('Volante', 'flyer', 'Impreso de una página o simple'),
                ('Flyer Doble', 'flyer', 'Flyer con doble cara'),
                ('Revista', 'paginated', 'Publicación paginada grapada'),
                ('Libro', 'paginated', 'Publicación encuadernada'),
                ('Catálogo', 'paginated', 'Catálogo de productos'),
                ('Tarjeta', 'card', 'Tarjetas de presentación')
        """))
        
        # Insertar Papeles - Datos reales de Papelsa (Lista Contado 30ene2026)
        print("📄 Insertando papeles...")
        # Formato: (code, name, type, subtype, width, height, price, is_adhesive)
        papers = [
            # Couche Brillante (impresión)
            ("CB45", "Couche Brillante 45x57", "couche", "brillo", 45, 57, 4082, False),
            ("CB48", "Couche Brillante 48x66", "couche", "brillo", 48, 66, 5045, False),
            ("CB50", "Couche Brillante 50x66", "couche", "brillo", 50, 66, 5359, False),
            ("CB66", "Couche Brillante 66x82", "couche", "brillo", 66, 82, 7499, False),
            # Couche Mate (impresión)
            ("CM45", "Couche Mate 45x57", "couche", "mate", 45, 57, 3971, False),
            ("CM48", "Couche Mate 48x66", "couche", "mate", 48, 66, 5023, False),
            ("CM50", "Couche Mate 50x66", "couche", "mate", 50, 66, 5337, False),
            # Bond Discovery (impresión)
            ("BD75", "Bond Discovery 75g", "bond", "mate", 60, 90, 1236, False),
            ("BD90", "Bond Discovery 90g", "bond", "mate", 60, 90, 1611, False),
            ("FB75", "Fotobond 75g", "bond", "mate", 60, 90, 1290, False),
            ("FB90", "Fotobond 90g", "bond", "mate", 60, 90, 1611, False),
            # Opalina (impresión)
            ("OP120", "Opalina 120g", "opalina", "mate", 60, 90, 4200, False),
            ("OP175", "Opalina 175g", "opalina", "mate", 60, 90, 5540, False),
            # Cartulina Sulfatada (SBS)
            ("SBS200", "SBS 200g", "cartulina", "mate", 60, 90, 3800, False),
            ("SBS250", "SBS 250g", "cartulina", "mate", 60, 90, 5138, False),
            # Kromecote (impresión premium)
            ("KR48", "Kromecote 48x66", "kromecote", "brillo", 48, 66, 7015, False),
            ("KR51", "Kromecote 51x66", "kromecote", "brillo", 51, 66, 7455, False),
            # === ADHESIVOS (is_adhesive=True) ===
            # Couche Adhesivo Brillante
            ("ADB44", "Adhesivo Couche Brillante 45x57", "adhesivo", "sticky", 45, 57, 4082, True),
            ("ADB48", "Adhesivo Couche Brillante 48x66", "adhesivo", "sticky", 48, 66, 5045, True),
            ("ADB51", "Adhesivo Couche Brillante 50x66", "adhesivo", "sticky", 50, 66, 5359, True),
            ("ADB82", "Adhesivo Couche Brillante 66x82", "adhesivo", "sticky", 66, 82, 7499, True),
            # Couche Adhesivo Mate
            ("ADM44", "Adhesivo Couche Mate 45x57", "adhesivo", "sticky", 45, 57, 3971, True),
            ("ADM48", "Adhesivo Couche Mate 48x66", "adhesivo", "sticky", 48, 66, 5023, True),
            ("ADM51", "Adhesivo Couche Mate 50x66", "adhesivo", "sticky", 50, 66, 5337, True),
            # Adhesivo Removible
            ("ADREM", "Adhesivo Removible 50x70", "adhesivo", "removible", 50, 70, 14152, True),
            # Adhesivo Refrigeración
            ("ADREF", "Adhesivo Refrigeración 50x66", "adhesivo", "refrigeracion", 50, 66, 7999, True),
            # Adhesivo Opaque/Negro
            ("ADOPQ", "Adhesivo Opaque 50x70", "adhesivo", "opaco", 50, 70, 7553, True),
            # Adhesivo PVC
            ("ADPVCW", "Adhesivo PVC Blanco 50x70", "adhesivo", "pvc", 50, 70, 10257, True),
            ("ADPVCT", "Adhesivo PVC Transparente 50x70", "adhesivo", "pvc", 50, 70, 10257, True),
            # Adhesivo Vinil
            ("ADVIN", "Adhesivo Vinil 48x70", "adhesivo", "vinil", 48, 70, 19862, True),
            # Adhesivo Fluorescentes
            ("ADFLUA", "Adhesivo Fluorescente Amarillo 50x66", "adhesivo", "fluorescente", 50, 66, 9451, True),
            ("ADFLUN", "Adhesivo Fluorescente Naranja 50x66", "adhesivo", "fluorescente", 50, 66, 9451, True),
            ("ADFLUR", "Adhesivo Fluorescente Rojo 50x66", "adhesivo", "fluorescente", 50, 66, 9451, True),
            ("ADFLUV", "Adhesivo Fluorescente Verde 50x66", "adhesivo", "fluorescente", 50, 66, 9451, True),
            # Adhesivo Oro/Plata
            ("ADORO", "Adhesivo Oro Foil 50x66", "adhesivo", "foil", 50, 66, 17746, True),
            ("ADPLATA", "Adhesivo Plata Foil 50x66", "adhesivo", "foil", 50, 66, 15084, True),
            # Adhesivo Laser
            ("ADLAS", "Adhesivo Laser Bond 50x70", "adhesivo", "laser", 50, 70, 7083, True),
        ]
        
        for code, name, paper_type, subtype, width, height, price, is_adhesive in papers:
            # Extraer gramaje del nombre (ej: "Couche Brillante 90" -> 90)
            weight = 0
            for part in name.split():
                if part.endswith('g'):
                    try:
                        weight = int(part[:-1])
                        break
                    except:
                        pass
                elif part.isdigit():
                    weight = int(part)
                    break
            
            conn.execute(text("""
                INSERT INTO papers (code, name, type, subtype, width_cm, height_cm, weight_gr, price_per_thousand, price_per_sheet, is_adhesive, is_active)
                VALUES (:code, :name, :type, :subtype, :width, :height, :weight, :price_thousand, :price_sheet, :is_adhesive, TRUE)
            """), {
                "code": code, "name": name, "type": paper_type, "subtype": subtype,
                "width": width, "height": height, "weight": weight,
                "price_thousand": price, "price_sheet": price / 1000,
                "is_adhesive": is_adhesive
            })
        
        # Insertar Laminados
        print("✨ Insertando laminados...")
        conn.execute(text("""
            INSERT INTO laminates (name, billing_unit, price, minimum_cost) VALUES
                ('Brillo 125', 'per_sqm', 12.00, 150.00),
                ('Mate 125', 'per_sqm', 14.00, 150.00),
                ('Soft Touch', 'per_sqm', 18.00, 200.00)
        """))
        
        conn.commit()
        print("✅ Base de datos inicializada correctamente!")
        
        # Mostrar resumen
        result = conn.execute(text("SELECT COUNT(*) FROM papers"))
        print(f"📊 Total papeles: {result.scalar()}")
        
        result = conn.execute(text("SELECT name, print_width_cm, print_height_cm FROM presses"))
        press = result.fetchone()
        print(f"🖨️ Prensa: {press[0]} ({press[1]}x{press[2]} cm)")

if __name__ == "__main__":
    init_db()
