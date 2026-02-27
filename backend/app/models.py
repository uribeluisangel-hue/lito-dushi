"""
Modelos SQLAlchemy para la base de datos.
"""

from sqlalchemy import Column, Integer, String, Float, Boolean, Text, ForeignKey, Numeric, JSON, DateTime
from sqlalchemy.orm import relationship
from datetime import datetime

from .database import Base


class Press(Base):
    """Modelo de Prensa/Máquina de impresión."""
    __tablename__ = "presses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    max_width_cm = Column(Numeric(6, 2), nullable=False)
    max_height_cm = Column(Numeric(6, 2), nullable=False)
    print_width_cm = Column(Numeric(6, 2), nullable=False)
    print_height_cm = Column(Numeric(6, 2), nullable=False)
    grip_cm = Column(Numeric(4, 2), default=2.0)
    gutter_cm = Column(Numeric(4, 2), default=0.6)
    cut_guide_cm = Column(Numeric(4, 2), default=1.0)
    colors = Column(Integer, default=4)
    price_per_thousand = Column(Numeric(10, 2), nullable=False)
    price_per_hour = Column(Numeric(10, 2))
    sheets_per_hour = Column(Integer, default=8000)
    min_waste_sheets = Column(Integer, default=150)
    waste_percentage = Column(Numeric(5, 4), default=0.10)
    plate_price = Column(Numeric(10, 2), default=300.0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Paper(Base):
    """Modelo de Papel."""
    __tablename__ = "papers"
    
    id = Column(Integer, primary_key=True, index=True)
    code = Column(String(50), unique=True, nullable=False)
    name = Column(String(255), nullable=False)
    type = Column(String(100), nullable=False)  # 'couche', 'bond', 'cartulina', 'adhesivo', etc.
    subtype = Column(String(100))  # 'brillo', 'mate', 'sticky', etc.
    width_cm = Column(Numeric(5, 2), nullable=False)
    height_cm = Column(Numeric(5, 2), nullable=False)
    weight_gr = Column(Integer)
    thickness_pts = Column(Numeric(5, 2))
    price_per_thousand = Column(Numeric(10, 2), nullable=False)
    price_per_sheet = Column(Numeric(10, 4), nullable=False)
    supplier = Column(String(100), default='Papelesa')
    absorption_code = Column(Integer, default=1)
    is_adhesive = Column(Boolean, default=False)  # True si es autoadhesivo
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Ink(Base):
    """Modelo de Tinta."""
    __tablename__ = "inks"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    price_per_kg = Column(Numeric(10, 2), nullable=False)
    consumption_kg_per_thousand = Column(Numeric(8, 4), nullable=False)
    minimum_cost = Column(Numeric(10, 2), default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ProductType(Base):
    """Modelo de Tipo de Producto."""
    __tablename__ = "product_types"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    category = Column(String(50), nullable=False)
    description = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    finishings = relationship("ProductFinishing", back_populates="product_type")


class ProductFinishing(Base):
    """Modelo de Acabado por Producto."""
    __tablename__ = "product_finishings"
    
    id = Column(Integer, primary_key=True, index=True)
    product_type_id = Column(Integer, ForeignKey("product_types.id", ondelete="CASCADE"))
    name = Column(String(100), nullable=False)
    billing_unit = Column(String(50), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    price_per_hour = Column(Numeric(10, 2))
    units_per_hour = Column(Integer)
    minimum_cost = Column(Numeric(10, 2), default=0)
    is_fixed_cost = Column(Boolean, default=False)
    is_material = Column(Boolean, default=False)
    sort_order = Column(Integer, default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    product_type = relationship("ProductType", back_populates="finishings")


class Laminate(Base):
    """Modelo de Laminado/Barniz."""
    __tablename__ = "laminates"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    billing_unit = Column(String(50), nullable=False)
    price = Column(Numeric(10, 2), nullable=False)
    minimum_cost = Column(Numeric(10, 2), default=0)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class Client(Base):
    """Modelo de Cliente."""
    __tablename__ = "clients"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    company = Column(String(255))
    email = Column(String(255))
    phone = Column(String(50))
    address = Column(Text)
    notes = Column(Text)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    quotes = relationship("Quote", back_populates="client")


class Quote(Base):
    """Modelo de Cotización."""
    __tablename__ = "quotes"
    
    id = Column(Integer, primary_key=True, index=True)
    quote_number = Column(String(20), unique=True, nullable=False)
    client_id = Column(Integer, ForeignKey("clients.id"))
    reference = Column(String(255))
    status = Column(String(20), default="draft")
    notes = Column(Text)
    utility_percentage = Column(Numeric(5, 2), default=0)
    commission_percentage = Column(Numeric(5, 2), default=0)
    subtotal = Column(Numeric(12, 2), default=0)
    total = Column(Numeric(12, 2), default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    client = relationship("Client", back_populates="quotes")
    items = relationship("QuoteItem", back_populates="quote", cascade="all, delete-orphan")


class QuoteItem(Base):
    """Modelo de Renglón de Cotización."""
    __tablename__ = "quote_items"
    
    id = Column(Integer, primary_key=True, index=True)
    quote_id = Column(Integer, ForeignKey("quotes.id", ondelete="CASCADE"))
    sort_order = Column(Integer, default=0)
    
    # Referencias
    product_type_id = Column(Integer, ForeignKey("product_types.id"))
    paper_id = Column(Integer, ForeignKey("papers.id"))
    press_id = Column(Integer, ForeignKey("presses.id"))
    ink_id = Column(Integer, ForeignKey("inks.id"))
    laminate_id = Column(Integer, ForeignKey("laminates.id"))
    
    # Especificaciones
    quantity = Column(Integer, nullable=False)
    pages = Column(Integer, nullable=False)
    width_cm = Column(Numeric(6, 2), nullable=False)
    height_cm = Column(Numeric(6, 2), nullable=False)
    colors_front = Column(Integer, default=4)
    colors_back = Column(Integer, default=0)
    is_vuelta_bandera = Column(Boolean, default=False)
    
    # Resultados
    units_per_sheet = Column(Integer)
    num_forms = Column(Integer)
    sheets_needed = Column(Integer)
    waste_sheets = Column(Integer)
    total_sheets = Column(Integer)
    total_plates = Column(Integer)
    total_press_passes = Column(Integer)
    
    # Costos
    cost_papel = Column(Numeric(12, 2), default=0)
    cost_plates = Column(Numeric(12, 2), default=0)
    cost_press = Column(Numeric(12, 2), default=0)
    cost_ink = Column(Numeric(12, 2), default=0)
    cost_finishings = Column(Numeric(12, 2), default=0)
    cost_laminate = Column(Numeric(12, 2), default=0)
    subtotal = Column(Numeric(12, 2), default=0)
    total = Column(Numeric(12, 2), default=0)
    unit_price = Column(Numeric(12, 4), default=0)
    
    # Datos adicionales
    imposition_data = Column(JSON)
    
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    quote = relationship("Quote", back_populates="items")
    cost_lines = relationship("QuoteCostLine", back_populates="quote_item", cascade="all, delete-orphan")


class QuoteCostLine(Base):
    """Modelo de Línea de Costo Detallada."""
    __tablename__ = "quote_cost_lines"
    
    id = Column(Integer, primary_key=True, index=True)
    quote_item_id = Column(Integer, ForeignKey("quote_items.id", ondelete="CASCADE"))
    formula = Column(String(50))
    name = Column(String(255), nullable=False)
    quantity = Column(Numeric(12, 4))
    unit_price = Column(Numeric(12, 4))
    total = Column(Numeric(12, 2))
    is_fixed = Column(Boolean, default=False)
    is_material = Column(Boolean, default=False)
    sort_order = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    quote_item = relationship("QuoteItem", back_populates="cost_lines")