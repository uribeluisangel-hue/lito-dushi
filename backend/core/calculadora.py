"""
Módulo de Calculadora - Cálculo de Costos por Componente

Este módulo contiene la lógica para calcular los costos de cada componente
de una cotización: papel, planchas, impresión, tinta, acabados y laminado.
"""

from dataclasses import dataclass, field
from typing import Optional
from math import ceil

from .imposicion import (
    calcular_cabida,
    calcular_num_formas,
    calcular_pliegos,
    calcular_planchas,
    calcular_tiros_prensa,
    ImpositionResult,
)


@dataclass
class CostLine:
    """Una línea de costo individual."""
    formula: str
    name: str
    quantity: float
    unit: str
    unit_price: float
    total: float
    is_fixed: bool = False
    is_material: bool = False


@dataclass
class RenglonResult:
    """Resultado del cálculo de un renglón de cotización."""
    # Especificaciones
    quantity: int
    pages: int
    width_cm: float
    height_cm: float
    colors_front: int
    colors_back: int
    is_vuelta_bandera: bool
    
    # Imposición
    imposition: ImpositionResult
    num_forms: int
    pages_per_sheet: int
    
    # Pliegos y planchas
    production_sheets: int
    waste_sheets: int
    total_sheets: int
    total_plates: int
    total_press_passes: int
    
    # Costos individuales
    cost_lines: list[CostLine] = field(default_factory=list)
    cost_papel: float = 0.0
    cost_plates: float = 0.0
    cost_press: float = 0.0
    cost_ink: float = 0.0
    cost_finishings: float = 0.0
    cost_laminate: float = 0.0
    
    # Totales
    subtotal: float = 0.0
    total: float = 0.0
    unit_price: float = 0.0


@dataclass
class Paper:
    """Datos de un papel."""
    id: int
    name: str
    width_cm: float
    height_cm: float
    weight_gr: int
    price_per_sheet: float
    absorption_code: int = 1  # 0=periódico, 1=bond, 2=recubierto


@dataclass
class Press:
    """Datos de una prensa."""
    id: int
    name: str
    print_width_cm: float      # Ancho área imprimible
    print_height_cm: float     # Alto área imprimible
    grip_cm: float            # Pinza (espacio no usable)
    gutter_cm: float          # Medianil entre piezas
    guide_cm: float           # Guías (margen en bordes del pliego)
    price_per_thousand: float # Precio por millar de tiros por color
    min_waste_sheets: int
    waste_percentage: float
    plate_price: float


@dataclass
class Ink:
    """Datos de una tinta."""
    id: int
    name: str
    price_per_kg: float
    consumption_kg_per_thousand: float
    minimum_cost: float


@dataclass
class ProductFinishing:
    """Datos de un acabado."""
    id: int
    name: str
    billing_unit: str  # 'per_copy', 'per_thousand', 'global'
    price: float
    minimum_cost: float


@dataclass
class Laminate:
    """Datos de un laminado."""
    id: int
    name: str
    price_per_sqm: float
    minimum_cost: float


def calcular_costo_tinta(
    total_press_passes: int,
    colors: int,
    ink: Ink,
) -> float:
    """
    Calcula el costo de tinta basado en los tiros de prensa.
    
    Args:
        total_press_passes: Total de tiros (pasadas)
        colors: Número de colores
        ink: Objeto Ink con precio y consumo
    
    Returns:
        Costo de tinta
    """
    # Consumo en miles de pliegos
    thousands = total_press_passes / 1000
    
    # Consumo total de tinta
    consumption = thousands * ink.consumption_kg_per_thousand * colors
    
    # Costo
    cost = consumption * ink.price_per_kg
    
    # Aplicar mínimo
    if cost < ink.minimum_cost:
        cost = ink.minimum_cost
    
    return cost


def calcular_costo_impresion(
    total_press_passes: int,
    colors_front: int,
    colors_back: int,
    press: Press,
) -> float:
    """
    Calcula el costo de impresión basado en los tiros por color.
    
    Costo = (tiros / 1000) × (colores_frente + colores_reverso) × precio_por_millar_color
    
    Args:
        total_press_passes: Total de tiros (pliegos impresos)
        colors_front: Número de colores en el frente
        colors_back: Número de colores en el reverso
        press: Objeto Press con precio por millar por color
    
    Returns:
        Costo de impresión
    """
    # Total de colores que se imprimen
    total_colors = colors_front + colors_back
    
    # Costo por millar por color
    thousands = total_press_passes / 1000
    return thousands * total_colors * press.price_per_thousand


def calcular_costo_acabados(
    copies: int,
    pages: int,
    finishings: list[ProductFinishing],
) -> float:
    """
    Calcula el costo total de acabados.
    
    Args:
        copies: Número de ejemplares
        pages: Número de páginas
        finishings: Lista de acabados del producto
    
    Returns:
        Costo total de acabados
    """
    total = 0.0
    
    for finishing in finishings:
        if finishing.billing_unit == 'per_copy':
            quantity = copies
        elif finishing.billing_unit == 'per_thousand':
            quantity = copies / 1000
        elif finishing.billing_unit == 'per_page':
            quantity = copies * pages
        elif finishing.billing_unit == 'global':
            quantity = 1
        else:
            quantity = copies
        
        cost = quantity * finishing.price
        
        # Aplicar mínimo
        if finishing.minimum_cost > 0 and cost < finishing.minimum_cost:
            cost = finishing.minimum_cost
        
        total += cost
    
    return total


def calcular_costo_laminado(
    total_sheets: int,
    paper_width: float,
    paper_height: float,
    laminate: Laminate,
) -> float:
    """
    Calcula el costo de laminado.
    
    Args:
        total_sheets: Total de pliegos
        paper_width: Ancho del pliego (cm)
        paper_height: Alto del pliego (cm)
        laminate: Objeto Laminate con precio por m²
    
    Returns:
        Costo de laminado
    """
    # Área por pliego en m²
    area_per_sheet = (paper_width * paper_height) / 10000
    
    # Área total
    total_area = total_sheets * area_per_sheet
    
    # Costo
    cost = total_area * laminate.price_per_sqm
    
    # Aplicar mínimo
    if cost < laminate.minimum_cost:
        cost = laminate.minimum_cost
    
    return cost


def calcular_costo_renglon(
    quantity: int,
    pages: int,
    width_cm: float,
    height_cm: float,
    colors_front: int,
    colors_back: int,
    is_vuelta_bandera: bool,
    paper: Paper,
    press: Press,
    ink: Ink,
    finishings: list[ProductFinishing],
    laminate: Optional[Laminate] = None,
    utility_percentage: float = 0.0,
    commission_percentage: float = 0.0,
) -> RenglonResult:
    """
    Calcula el costo completo de un renglón de cotización.
    
    Args:
        quantity: Número de ejemplares
        pages: Total de páginas del producto
        width_cm: Ancho de la página/pieza (cm)
        height_cm: Alto de la página/pieza (cm)
        colors_front: Colores en el frente
        colors_back: Colores en el reverso (0 si no hay)
        is_vuelta_bandera: Si usa técnica de vuelta de bandera
        paper: Objeto Paper con precio
        press: Objeto Press con configuración
        ink: Objeto Ink con precio y consumo
        finishings: Lista de acabados
        laminate: Objeto Laminate (opcional)
        utility_percentage: Porcentaje de utilidad
        commission_percentage: Porcentaje de comisión
    
    Returns:
        RenglonResult con todos los cálculos
    """
    cost_lines = []
    
    # 1. Imposición (cabida)
    imposition = calcular_cabida(
        width_cm, height_cm,
        press.print_width_cm, press.print_height_cm,
        press.gutter_cm, press.guide_cm
    )
    
    if imposition.units_per_sheet == 0:
        raise ValueError(f"La pieza {width_cm}×{height_cm} no cabe en la prensa {press.name}")
    
    # 2. Formas
    sides_printed = 2 if colors_back > 0 else 1
    pages_per_sheet = imposition.units_per_sheet * sides_printed
    num_forms = calcular_num_formas(pages, pages_per_sheet)
    
    # 3. Pliegos de papel
    pliegos = calcular_pliegos(
        quantity, num_forms,
        press.min_waste_sheets, press.waste_percentage
    )
    
    # 4. Planchas
    planchas = calcular_planchas(
        num_forms, colors_front, colors_back,
        is_vuelta_bandera, press.plate_price
    )
    
    # 5. Tiros de prensa
    total_press_passes = calcular_tiros_prensa(pliegos['total_sheets'], colors_back)
    
    # 6. Total de colores
    total_colors = colors_front + colors_back
    
    # ========== COSTOS ==========
    
    # Costo Papel
    cost_papel = pliegos['total_sheets'] * paper.price_per_sheet
    cost_lines.append(CostLine(
        formula="PAPEL",
        name=f"Papel {paper.name}",
        quantity=pliegos['total_sheets'],
        unit="pliegos",
        unit_price=paper.price_per_sheet,
        total=cost_papel,
        is_material=True
    ))
    
    # Costo Planchas
    cost_plates = planchas['total_cost']
    cost_lines.append(CostLine(
        formula="PLACAS",
        name="Planchas Offset",
        quantity=planchas['total_plates'],
        unit="planchas",
        unit_price=press.plate_price,
        total=cost_plates,
        is_fixed=True
    ))
    
    # Costo Impresión - SIN MERMA (solo sobre producción)
    # Costo = (pliegos_producción / 1000) × colores × precio_millar_color
    # El precio es por millar POR COLOR
    production_sheets = pliegos['production_sheets']
    cost_press = (production_sheets / 1000) * total_colors * press.price_per_thousand
    cost_lines.append(CostLine(
        formula="IMPRESION",
        name="Impresión Offset",
        quantity=production_sheets / 1000,
        unit="millares",
        unit_price=press.price_per_thousand * total_colors,
        total=cost_press,
        is_fixed=True
    ))
    
    # NOTA: La tinta NO se cobra al cliente (está incluida en el precio de impresión)
    # Se mantiene el cálculo interno pero no se incluye en el total
    cost_ink = 0.0  # calcular_costo_tinta(total_press_passes, total_colors, ink)
    
    # Costo Acabados
    cost_finishings = calcular_costo_acabados(quantity, pages, finishings)
    if cost_finishings > 0:
        cost_lines.append(CostLine(
            formula="ACABADOS",
            name="Acabados varios",
            quantity=1,
            unit="global",
            unit_price=cost_finishings,
            total=cost_finishings,
            is_fixed=False
        ))
    
    # Costo Laminado
    cost_laminate = 0.0
    if laminate:
        cost_laminate = calcular_costo_laminado(
            pliegos['total_sheets'],
            paper.width_cm, paper.height_cm,
            laminate
        )
        cost_lines.append(CostLine(
            formula="LAMINADO",
            name=laminate.name,
            quantity=pliegos['total_sheets'] * (paper.width_cm * paper.height_cm) / 10000,
            unit="m²",
            unit_price=laminate.price_per_sqm,
            total=cost_laminate,
            is_material=True
        ))
    
    # Subtotal (sin utilidad ni comisión)
    subtotal = (cost_papel + cost_plates + cost_press + 
                cost_ink + cost_finishings + cost_laminate)
    
    # Total con utilidad y comisión
    total = subtotal * (1 + utility_percentage / 100) * (1 + commission_percentage / 100)
    
    # Precio unitario
    unit_price = total / quantity if quantity > 0 else 0
    
    return RenglonResult(
        quantity=quantity,
        pages=pages,
        width_cm=width_cm,
        height_cm=height_cm,
        colors_front=colors_front,
        colors_back=colors_back,
        is_vuelta_bandera=is_vuelta_bandera,
        imposition=imposition,
        num_forms=num_forms,
        pages_per_sheet=pages_per_sheet,
        production_sheets=pliegos['production_sheets'],
        waste_sheets=pliegos['total_waste'],
        total_sheets=pliegos['total_sheets'],
        total_plates=planchas['total_plates'],
        total_press_passes=total_press_passes,
        cost_lines=cost_lines,
        cost_papel=cost_papel,
        cost_plates=cost_plates,
        cost_press=cost_press,
        cost_ink=cost_ink,
        cost_finishings=cost_finishings,
        cost_laminate=cost_laminate,
        subtotal=subtotal,
        total=total,
        unit_price=unit_price,
    )


# =============================================
# EJEMPLOS DE USO
# =============================================
if __name__ == "__main__":
    # Datos de ejemplo
    paper = Paper(
        id=1,
        name="Couché 61×90 115gr",
        width_cm=61.0,
        height_cm=90.0,
        weight_gr=115,
        price_per_sheet=1.407,
        absorption_code=2
    )
    
    press = Press(
        id=1,
        name="Heidelberg 72x102",
        print_width_cm=68.0,
        print_height_cm=98.0,
        grip_cm=2.0,
        gutter_cm=0.6,
        price_per_thousand=4500.0,
        min_waste_sheets=150,
        waste_percentage=0.10,
        plate_price=300.0
    )
    
    ink = Ink(
        id=1,
        name="Tinta Policromía",
        price_per_kg=320.0,
        consumption_kg_per_thousand=1.0,
        minimum_cost=500.0
    )
    
    finishings = [
        ProductFinishing(1, "Alce Revista", "per_copy", 0.25, 0),
        ProductFinishing(2, "Pliegue Revista", "per_copy", 0.30, 0),
    ]
    
    print("=== Ejemplo: Revista 1000 copias, 32 páginas, carta, 4+4 colores ===")
    print()
    
    # Interiores
    result = calcular_costo_renglon(
        quantity=1000,
        pages=32,
        width_cm=21.6,
        height_cm=27.9,
        colors_front=4,
        colors_back=4,
        is_vuelta_bandera=False,
        paper=paper,
        press=press,
        ink=ink,
        finishings=finishings,
    )
    
    print(f"Interiores:")
    print(f"  Cabida: {result.imposition.units_per_sheet} páginas/cara")
    print(f"  Formas: {result.num_forms}")
    print(f"  Pliegos: {result.total_sheets} (producción: {result.production_sheets}, merma: {result.waste_sheets})")
    print(f"  Planchas: {result.total_plates}")
    print(f"  Tiros: {result.total_press_passes}")
    print(f"  Costo papel: ${result.cost_papel:.2f}")
    print(f"  Costo planchas: ${result.cost_plates:.2f}")
    print(f"  Costo impresión: ${result.cost_press:.2f}")
    print(f"  Costo tinta: ${result.cost_ink:.2f}")
    print(f"  Subtotal: ${result.subtotal:.2f}")
    print(f"  Total: ${result.total:.2f}")
    print(f"  Precio unitario: ${result.unit_price:.4f}")
    print()
    
    # Portada con vuelta de bandera
    paper_cover = Paper(
        id=2,
        name="Couché 61×90 300gr",
        width_cm=61.0,
        height_cm=90.0,
        weight_gr=300,
        price_per_sheet=2.800,
        absorption_code=2
    )
    
    result_cover = calcular_costo_renglon(
        quantity=1000,
        pages=4,  # Portada + contraportada + 2 páginas interiores
        width_cm=43.2,  # Tamaño abierto de portada
        height_cm=27.9,
        colors_front=4,
        colors_back=4,
        is_vuelta_bandera=True,  # Vuelta de bandera
        paper=paper_cover,
        press=press,
        ink=ink,
        finishings=[],
    )
    
    print(f"Portada (vuelta de bandera):")
    print(f"  Cabida: {result_cover.imposition.units_per_sheet} portadas/cara")
    print(f"  Formas: {result_cover.num_forms}")
    print(f"  Pliegos: {result_cover.total_sheets}")
    print(f"  Planchas: {result_cover.total_plates} (vs 8 si no fuera vuelta de bandera)")
    print(f"  Costo papel: ${result_cover.cost_papel:.2f}")
    print(f"  Costo planchas: ${result_cover.cost_plates:.2f}")
    print(f"  Total: ${result_cover.total:.2f}")
    print()
    
    print(f"=== TOTAL COTIZACIÓN: ${result.total + result_cover.total:.2f} ===")