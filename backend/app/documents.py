"""
Módulo para generar órdenes de producción y compras.
"""

from datetime import datetime
from typing import Optional
from dataclasses import dataclass


@dataclass
class ProductionOrderData:
    """Datos para generar una orden de producción."""
    order_number: str
    client_name: str
    job_name: str
    pages: int
    width_cm: float
    height_cm: float
    colors_front: int
    colors_back: int
    quantity: int
    paper_name: str
    paper_size: str
    units_per_sheet: int
    num_forms: int
    production_sheets: int
    waste_sheets: int
    total_sheets: int
    total_plates: int
    total_press_passes: int
    cost_paper: float
    cost_plates: float
    cost_press: float
    cost_finishings: float
    cost_laminate: float
    total_cost: float
    notes: Optional[str] = None


@dataclass
class PurchaseOrderItem:
    """Ítem de orden de compra."""
    name: str
    description: str
    quantity: float
    unit: str
    unit_price: float
    total: float


@dataclass
class PurchaseOrderData:
    """Datos para generar una orden de compra."""
    order_number: str
    supplier: str
    production_order_number: str
    items: list
    notes: Optional[str] = None


def generate_production_order(data: ProductionOrderData) -> str:
    """
    Genera una orden de producción en formato texto.
    
    Args:
        data: Datos de la orden de producción
    
    Returns:
        Orden de producción formateada como string
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    total_colors = data.colors_front + data.colors_back
    
    return f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                           ORDEN DE PRODUCCIÓN                               ║
╚══════════════════════════════════════════════════════════════════════════════╝

FOLIO: {data.order_number}
Fecha: {now}

═══════════════════════════════════════════════════════════════════════════════
DATOS DEL CLIENTE
═══════════════════════════════════════════════════════════════════════════════
Cliente: {data.client_name}
Trabajo: {data.job_name}

═══════════════════════════════════════════════════════════════════════════════
ESPECIFICACIONES DEL TRABAJO
═══════════════════════════════════════════════════════════════════════════════
Páginas:          {data.pages}
Tamaño:           {data.width_cm} x {data.height_cm} cm
Colores Frente:   {data.colors_front}
Colores Reverso:  {data.colors_back}
Colores Totales:  {total_colors}
Cantidad:         {data.quantity:,} ejemplares

═══════════════════════════════════════════════════════════════════════════════
MATERIALES
═══════════════════════════════════════════════════════════════════════════════
Papel:            {data.paper_name}
Tamaño Papel:     {data.paper_size}

═══════════════════════════════════════════════════════════════════════════════
CÁLCULOS DE PRODUCCIÓN
═══════════════════════════════════════════════════════════════════════════════
Cabida:           {data.units_per_sheet} páginas/pliego
Formas:           {data.num_forms}
Pliegos Prod:     {data.production_sheets:,}
Merma:            {data.waste_sheets:,}
Pliegos Totales:  {data.total_sheets:,}
Planchas:         {data.total_plates}
Tiros Totales:    {data.total_press_passes:,}

═══════════════════════════════════════════════════════════════════════════════
COSTOS DE PRODUCCIÓN
═══════════════════════════════════════════════════════════════════════════════
Papel:            ${data.cost_paper:,.2f}
Planchas:         ${data.cost_plates:,.2f}
Impresión:        ${data.cost_press:,.2f}
Acabados:         ${data.cost_finishings:,.2f}
Laminado:         ${data.cost_laminate:,.2f}
───────────────────────────────────────────────────────────────────────────────
TOTAL:            ${data.total_cost:,.2f}

═══════════════════════════════════════════════════════════════════════════════
OBSERVACIONES
═══════════════════════════════════════════════════════════════════════════════
{data.notes or "Sin observaciones"}


╔══════════════════════════════════════════════════════════════════════════════╗
║                    FIRMA DE AUTORIZACIÓN                                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  _________________________          _________________________                ║
║  Autorizó Producción                     Gerente de Planta                  ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""


def generate_purchase_order(data: PurchaseOrderData) -> str:
    """
    Genera una orden de compra en formato texto.
    
    Args:
        data: Datos de la orden de compra
    
    Returns:
        Orden de compra formateada como string
    """
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    # Calcular subtotal
    subtotal = sum(item.total for item in data.items)
    tax = subtotal * 0.16  # IVA 16%
    total = subtotal + tax
    
    # Generar tabla de ítems
    items_text = ""
    for i, item in enumerate(data.items, 1):
        items_text += f"""
{i:2}. {item.name}
    Descripción: {item.description}
    Cantidad: {item.quantity:,.2f} {item.unit}
    Precio Unit: ${item.unit_price:,.2f}
    Importe:    ${item.total:,.2f}
"""

    return f"""
╔══════════════════════════════════════════════════════════════════════════════╗
║                           ORDEN DE COMPRA                                    ║
╚══════════════════════════════════════════════════════════════════════════════╝

FOLIO: {data.order_number}
Fecha: {now}
Orden de Producción: {data.production_order_number}
Proveedor: {data.supplier}

═══════════════════════════════════════════════════════════════════════════════
MATERIALES
═══════════════════════════════════════════════════════════════════════════════
{items_text}
═══════════════════════════════════════════════════════════════════════════════
RESUMEN
═══════════════════════════════════════════════════════════════════════════════
Subtotal:       ${subtotal:,.2f}
IVA (16%):      ${tax:,.2f}
───────────────────────────────────────────────────────────────────────────────
TOTAL:          ${total:,.2f}

═══════════════════════════════════════════════════════════════════════════════
OBSERVACIONES
═══════════════════════════════════════════════════════════════════════════════
{data.notes or "Sin observaciones"}


╔══════════════════════════════════════════════════════════════════════════════╗
║                    FIRMA DE AUTORIZACIÓN                                     ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  _________________________          _________________________                ║
║  Autorizó Compras                     Gerente de Finanzas                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""


def calculate_purchase_materials(
    production_sheets: int,
    total_plates: int,
    paper_name: str,
    paper_price: float,
    plate_price: float,
) -> list:
    """
    Calcula los materiales necesarios para una orden de compra.
    
    Args:
        production_sheets: Pliegos de producción
        total_plates: Total de planchas
        paper_name: Nombre del papel
        paper_price: Precio por pliego
        plate_price: Precio por plancha
    
    Returns:
        Lista de PurchaseOrderItem
    """
    items = []
    
    # Papel
    items.append(PurchaseOrderItem(
        name=f"Comprar {paper_name}",
        description=f"Pliegos de papel para producción",
        quantity=production_sheets,
        unit="pliegos",
        unit_price=paper_price,
        total=production_sheets * paper_price
    ))
    
    # Planchas
    items.append(PurchaseOrderItem(
        name="Planchas Offset",
        description=f"Planchas para impresión offset",
        quantity=total_plates,
        unit="planchas",
        unit_price=plate_price,
        total=total_plates * plate_price
    ))
    
    return items
