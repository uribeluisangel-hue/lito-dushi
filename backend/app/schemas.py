"""
Esquemas Pydantic para validación de datos de la API.
"""

from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal


# ==================== SCHEMAS DE CONFIGURACIÓN ====================

class PressBase(BaseModel):
    name: str
    max_width_cm: float
    max_height_cm: float
    print_width_cm: float
    print_height_cm: float
    grip_cm: float = 2.0
    gutter_cm: float = 0.6
    cut_guide_cm: float = 1.0
    colors: int = 4
    price_per_thousand: float
    price_per_hour: Optional[float] = None
    sheets_per_hour: int = 8000
    min_waste_sheets: int = 150
    waste_percentage: float = 0.10
    plate_price: float = 300.0


class PressCreate(PressBase):
    pass


class PressResponse(PressBase):
    id: int
    is_active: bool
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class PaperBase(BaseModel):
    code: str
    name: str
    type: str
    subtype: Optional[str] = None
    width_cm: float
    height_cm: float
    weight_gr: Optional[int] = None
    price_per_thousand: float
    price_per_sheet: float
    absorption_code: Optional[int] = 1
    is_adhesive: Optional[bool] = False


class PaperCreate(PaperBase):
    pass


class PaperResponse(PaperBase):
    id: int
    is_active: bool
    is_adhesive: Optional[bool] = False
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


class InkBase(BaseModel):
    name: str
    price_per_kg: float
    consumption_kg_per_thousand: float
    minimum_cost: float = 0


class InkCreate(InkBase):
    pass


class InkResponse(InkBase):
    id: int
    is_active: bool

    class Config:
        from_attributes = True


class ProductTypeBase(BaseModel):
    name: str
    category: str
    description: Optional[str] = None


class ProductTypeCreate(ProductTypeBase):
    pass


class ProductTypeResponse(ProductTypeBase):
    id: int
    is_active: Optional[bool] = None

    class Config:
        from_attributes = True


class ProductFinishingBase(BaseModel):
    product_type_id: int
    name: str
    billing_unit: str
    price: float
    minimum_cost: float = 0
    is_fixed_cost: bool = False
    is_material: bool = False


class ProductFinishingCreate(ProductFinishingBase):
    pass


class ProductFinishingResponse(ProductFinishingBase):
    id: int
    is_active: Optional[bool] = None

    class Config:
        from_attributes = True


class LaminateBase(BaseModel):
    name: str
    billing_unit: str
    price: float
    minimum_cost: float = 0


class LaminateCreate(LaminateBase):
    pass


class LaminateResponse(LaminateBase):
    id: int
    is_active: Optional[bool] = None

    class Config:
        from_attributes = True


# ==================== SCHEMAS DE CLIENTES ====================

class ClientBase(BaseModel):
    name: str
    company: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    address: Optional[str] = None
    notes: Optional[str] = None


class ClientCreate(ClientBase):
    pass


class ClientUpdate(ClientBase):
    is_active: Optional[bool] = None


class ClientResponse(ClientBase):
    id: int
    is_active: Optional[bool] = None
    created_at: Optional[datetime] = None

    class Config:
        from_attributes = True


# ==================== SCHEMAS DE COTIZACIÓN ====================

class QuoteItemRequest(BaseModel):
    """Solicitud de un renglón de cotización."""
    product_type_id: int
    paper_id: Optional[int] = None  # None = optimizar automáticamente
    quantity: int
    pages: int
    width_cm: float
    height_cm: float
    colors_front: int = 4
    colors_back: int = 0
    is_vuelta_bandera: bool = False
    laminate_id: Optional[int] = None


class QuoteRequest(BaseModel):
    """Solicitud completa de cotización."""
    client_id: Optional[int] = None
    reference: str
    items: List[QuoteItemRequest]
    quantities: List[int] = Field(default_factory=lambda: [1000])
    utility_percentage: float = 0.0
    commission_percentage: float = 0.0


class CostLineResponse(BaseModel):
    """Línea de costo individual."""
    formula: str
    name: str
    quantity: float
    unit: str
    unit_price: float
    total: float
    is_fixed: bool = False
    is_material: bool = False


class QuoteItemResult(BaseModel):
    """Resultado de un renglón de cotización."""
    quantity: int
    pages: int
    width_cm: float
    height_cm: float
    colors_front: int
    colors_back: int
    is_vuelta_bandera: bool
    
    # Imposición
    units_per_sheet: int
    orientation: str
    num_forms: int
    
    # Pliegos y planchas
    production_sheets: int
    waste_sheets: int
    total_sheets: int
    total_plates: int
    total_press_passes: int
    
    # Costos
    cost_papel: float
    cost_plates: float
    cost_press: float
    cost_ink: float
    cost_finishings: float
    cost_laminate: float
    subtotal: float
    total: float
    unit_price: float
    
    cost_lines: List[CostLineResponse]


class QuoteOptionResult(BaseModel):
    """Una opción de cotización (combinación de papel)."""
    paper_id: int
    paper_name: str
    units_per_sheet: int
    is_recommended: bool = False
    quantities_results: List[QuoteItemResult]


class QuoteCalculateResponse(BaseModel):
    """Respuesta del cálculo de cotización."""
    request: QuoteRequest
    options: List[QuoteOptionResult]
    recommended_paper_id: Optional[int] = None


class QuoteCreate(BaseModel):
    """Datos para crear una cotización guardada."""
    quote_number: str
    client_id: Optional[int] = None
    reference: str
    notes: Optional[str] = None
    utility_percentage: float = 0.0
    commission_percentage: float = 0.0
    items_data: str  # JSON con los datos de los items


class QuoteResponse(BaseModel):
    """Cotización guardada."""
    id: int
    quote_number: str
    client_id: Optional[int]
    reference: str
    status: str
    notes: Optional[str]
    utility_percentage: float
    commission_percentage: float
    subtotal: float
    total: float
    created_at: datetime

    class Config:
        from_attributes = True


# ==================== SCHEMAS DE RESPUESTA GENERAL ====================

class MessageResponse(BaseModel):
    """Respuesta genérica de mensaje."""
    message: str


class HealthResponse(BaseModel):
    """Respuesta de health check."""
    status: str
    version: str