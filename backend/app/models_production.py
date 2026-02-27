"""
Modelos SQLAlchemy para Órdenes de Producción y Compras.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, Text, ForeignKey, Numeric, DateTime, JSON
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class ProductionOrder(Base):
    """Modelo de Orden de Producción."""
    __tablename__ = "production_orders"
    
    id = Column(Integer, primary_key=True, index=True)
    quote_id = Column(Integer, ForeignKey("quotes.id"), nullable=True)
    order_number = Column(String(50), unique=True, nullable=False)
    client_name = Column(String(255), nullable=False)
    job_name = Column(String(255), nullable=False)
    
    # Especificaciones del trabajo
    pages = Column(Integer, nullable=False)
    width_cm = Column(Numeric(6, 2), nullable=False)
    height_cm = Column(Numeric(6, 2), nullable=False)
    colors_front = Column(Integer, default=4)
    colors_back = Column(Integer, default=0)
    quantity = Column(Integer, nullable=False)
    
    # Materiales
    paper_id = Column(Integer, ForeignKey("papers.id"))
    paper_name = Column(String(255))
    paper_size = Column(String(50))
    
    # Cálculos de producción
    units_per_sheet = Column(Integer)  # Cabida
    num_forms = Column(Integer)  # Formas necesarias
    production_sheets = Column(Integer)  # Pliegos de producción
    waste_sheets = Column(Integer)  # Merma
    total_sheets = Column(Integer)  # Total pliegos
    total_plates = Column(Integer)  # Total planchas
    total_press_passes = Column(Integer)  # Tiros totales
    
    # Costos
    cost_paper = Column(Numeric(12, 2), default=0)
    cost_plates = Column(Numeric(12, 2), default=0)
    cost_press = Column(Numeric(12, 2), default=0)
    cost_finishings = Column(Numeric(12, 2), default=0)
    cost_laminate = Column(Numeric(12, 2), default=0)
    total_cost = Column(Numeric(12, 2), default=0)
    
    # Estado
    status = Column(String(50), default="pending")  # pending, in_progress, completed, cancelled
    notes = Column(Text)
    
    # Fechas
    production_date = Column(DateTime)
    delivery_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class PurchaseOrder(Base):
    """Modelo de Orden de Compra de Materiales."""
    __tablename__ = "purchase_orders"
    
    id = Column(Integer, primary_key=True, index=True)
    production_order_id = Column(Integer, ForeignKey("production_orders.id"), nullable=True)
    order_number = Column(String(50), unique=True, nullable=False)
    supplier = Column(String(255), nullable=False)
    
    # Materiales a comprar
    materials = Column(JSON)  # Lista de materiales {name, quantity, unit_price, total}
    
    # Totales
    subtotal = Column(Numeric(12, 2), default=0)
    tax = Column(Numeric(12, 2), default=0)
    total = Column(Numeric(12, 2), default=0)
    
    # Estado
    status = Column(String(50), default="pending")  # pending, ordered, received, cancelled
    notes = Column(Text)
    
    # Fechas
    order_date = Column(DateTime)
    expected_date = Column(DateTime)
    received_date = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ProductionMaterial(Base):
    """Modelo de Materiales de Producción (para inventario)."""
    __tablename__ = "production_materials"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    category = Column(String(50))  # paper, plate, ink, supplies
    
    # Unidad de medida
    unit = Column(String(20))  # pliegos, kg, litros, unidades
    
    # Stock
    current_stock = Column(Numeric(10, 2), default=0)
    min_stock = Column(Numeric(10, 2), default=0)
    max_stock = Column(Numeric(10, 2), default=0)
    
    # Precio
    unit_price = Column(Numeric(10, 2), default=0)
    supplier = Column(String(255))
    
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
