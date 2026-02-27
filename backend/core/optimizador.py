"""
Módulo Optimizador - Selección Óptima de Combinaciones

Este módulo prueba todas las combinaciones de papel disponibles para un trabajo
y devuelve las N mejores opciones ordenadas por costo total.
"""

from dataclasses import dataclass, field
from typing import Optional
from .calculadora import (
    calcular_costo_renglon,
    Paper,
    Press,
    Ink,
    ProductFinishing,
    Laminate,
    RenglonResult,
)


@dataclass
class QuoteOption:
    """Una opción de cotización (combinación de papel + configuración)."""
    paper: Paper
    press: Press
    imposition_data: dict
    is_recommended: bool = False
    
    # Resultados por cantidad
    quantities_results: dict[int, RenglonResult] = field(default_factory=dict)
    
    # Totales
    total_cost: float = 0.0
    unit_price: float = 0.0


@dataclass
class QuoteRequest:
    """Solicitud de cotización completa."""
    # Especificaciones del trabajo (requeridos primero)
    pages: int
    width_cm: float
    height_cm: float
    colors_front: int
    colors_back: int
    quantities: list[int]
    
    # Opcionales
    is_vuelta_bandera: bool = False
    finishings: list[ProductFinishing] = field(default_factory=list)
    laminate: Optional[Laminate] = None
    utility_percentage: float = 0.0
    commission_percentage: float = 0.0


@dataclass
class QuoteResult:
    """Resultado completo de una cotización."""
    request: QuoteRequest
    press: Press
    ink: Ink
    
    # Opciones de cotización (todas las combinaciones)
    options: list[QuoteOption] = field(default_factory=list)
    
    # Opción recomendada (la de menor costo)
    recommended_option: Optional[QuoteOption] = None
    
    # Totales generales
    total_options_tested: int = 0


def optimizar_cotizacion(
    request: QuoteRequest,
    available_papers: list[Paper],
    press: Press,
    ink: Ink,
    max_options: int = 5,
) -> QuoteResult:
    """
    Optimiza una cotización probando todas las combinaciones de papel.
    
    Args:
        request: Solicitud de cotización con especificaciones del trabajo
        available_papers: Lista de papeles disponibles para probar
        press: Prensa a utilizar
        ink: Tinta a utilizar
        max_options: Máximo número de opciones a devolver (default 5)
    
    Returns:
        QuoteResult con todas las opciones y la recomendada
    """
    options = []
    
    for paper in available_papers:
        try:
            # Calcular para cada cantidad solicitada
            quantities_results = {}
            total_cost_all_quantities = 0.0
            
            for quantity in request.quantities:
                result = calcular_costo_renglon(
                    quantity=quantity,
                    pages=request.pages,
                    width_cm=request.width_cm,
                    height_cm=request.height_cm,
                    colors_front=request.colors_front,
                    colors_back=request.colors_back,
                    is_vuelta_bandera=request.is_vuelta_bandera,
                    paper=paper,
                    press=press,
                    ink=ink,
                    finishings=request.finishings,
                    laminate=request.laminate,
                    utility_percentage=request.utility_percentage,
                    commission_percentage=request.commission_percentage,
                )
                quantities_results[quantity] = result
                total_cost_all_quantities += result.total
            
            # Crear opción
            option = QuoteOption(
                paper=paper,
                press=press,
                imposition_data={
                    'units_per_sheet': quantities_results[request.quantities[0]].imposition.units_per_sheet,
                    'orientation': quantities_results[request.quantities[0]].imposition.orientation,
                    'cols': quantities_results[request.quantities[0]].imposition.cols,
                    'rows': quantities_results[request.quantities[0]].imposition.rows,
                },
                quantities_results=quantities_results,
                total_cost=total_cost_all_quantities,
                unit_price=quantities_results[request.quantities[0]].unit_price,
            )
            options.append(option)
            
        except ValueError as e:
            # El papel no cabe en la prensa, skip
            print(f"  ⚠️ {paper.name}: {e}")
            continue
    
    # Ordenar por costo total (menor primero)
    options.sort(key=lambda x: x.total_cost)
    
    # Marcar la recomendada
    if options:
        options[0].is_recommended = True
    
    # Limitar a max_options
    options = options[:max_options]
    
    return QuoteResult(
        request=request,
        press=press,
        ink=ink,
        options=options,
        recommended_option=options[0] if options else None,
        total_options_tested=len(options),
    )


def optimizar_cotizacion_multi_renglon(
    requests: list[QuoteRequest],
    available_papers: list[Paper],
    press: Press,
    ink: Ink,
) -> list[QuoteResult]:
    """
    Optimiza una cotización con múltiples renglones.
    
    Cada renglón (portada, interiores) se calcula independientemente
    y los resultados se suman al final.
    
    Args:
        requests: Lista de solicitudes (una por renglón)
        available_papers: Lista de papeles disponibles
        press: Prensa a utilizar
        ink: Tinta a utilizar
    
    Returns:
        Lista de QuoteResult (uno por renglón)
    """
    results = []
    
    for i, request in enumerate(requests):
        print(f"\n=== Renglón {i+1}: {request.pages} páginas ===")
        result = optimizar_cotizacion(request, available_papers, press, ink)
        results.append(result)
        
        if result.recommended_option:
            print(f"  Recomendado: {result.recommended_option.paper.name}")
            print(f"  Costo: ${result.recommended_option.total_cost:.2f}")
    
    return results


# =============================================
# EJEMPLO DE USO
# =============================================
if __name__ == "__main__":
    # Papeles disponibles
    papers = [
        Paper(id=1, name="Couché 57×87 115gr", width_cm=57.0, height_cm=87.0, 
              weight_gr=115, price_per_sheet=1.213, absorption_code=2),
        Paper(id=2, name="Couché 61×90 115gr", width_cm=61.0, height_cm=90.0, 
              weight_gr=115, price_per_sheet=1.407, absorption_code=2),
        Paper(id=3, name="Couché 70×95 115gr", width_cm=70.0, height_cm=95.0, 
              weight_gr=115, price_per_sheet=1.537, absorption_code=2),
        Paper(id=4, name="Bond 61×90 75gr", width_cm=61.0, height_cm=90.0, 
              weight_gr=75, price_per_sheet=0.974, absorption_code=1),
    ]
    
    # Prensa
    press = Press(
        id=1,
        name="Heidelberg Speedmaster",
        print_width_cm=68.0,
        print_height_cm=98.0,
        grip_cm=2.0,
        gutter_cm=0.6,
        price_per_thousand=4500.0,
        min_waste_sheets=150,
        waste_percentage=0.10,
        plate_price=300.0
    )
    
    # Tinta
    ink = Ink(
        id=1,
        name="Tinta Policromía",
        price_per_kg=320.0,
        consumption_kg_per_thousand=1.0,
        minimum_cost=500.0
    )
    
    # Acabados
    finishings = [
        ProductFinishing(1, "Alce", "per_copy", 0.25, 0),
        ProductFinishing(2, "Pliegue", "per_copy", 0.30, 0),
    ]
    
    # Solicitud de cotización
    request = QuoteRequest(
        pages=32,
        width_cm=21.6,
        height_cm=27.9,
        colors_front=4,
        colors_back=4,
        is_vuelta_bandera=False,
        quantities=[1000, 2000, 5000],
        finishings=finishings,
        utility_percentage=30.0,
        commission_percentage=5.0,
    )
    
    print("=== OPTIMIZANDO COTIZACIÓN ===")
    print(f"Trabajo: {request.pages} páginas, {request.width_cm}×{request.height_cm} cm")
    print(f"Colores: {request.colors_front}+{request.colors_back}")
    print(f"Cantidades: {request.quantities}")
    print(f"Papeles a probar: {len(papers)}")
    print()
    
    result = optimizar_cotizacion(request, papers, press, ink)
    
    print(f"\n=== RESULTADOS ({result.total_options_tested} opciones) ===")
    for i, option in enumerate(result.options):
        print(f"\nOpción {i+1}: {option.paper.name}")
        print(f"  Cabida: {option.imposition_data['units_per_sheet']} pág/cara")
        print(f"  Costo total: ${option.total_cost:.2f}")
        print(f"  Precio unitario (1000): ${option.quantities_results[1000].unit_price:.4f}")
        
        if option.is_recommended:
            print(f"  ⭐ RECOMENDADO")
    
    if result.recommended_option:
        print(f"\n=== MEJOR OPCIÓN: {result.recommended_option.paper.name} ===")
        print(f"Detalle para 1000 copias:")
        r = result.recommended_option.quantities_results[1000]
        print(f"  Pliegos: {r.total_sheets}")
        print(f"  Planchas: {r.total_plates}")
        print(f"  Costo papel: ${r.cost_papel:.2f}")
        print(f"  Costo planchas: ${r.cost_plates:.2f}")
        print(f"  Costo impresión: ${r.cost_press:.2f}")
        print(f"  Subtotal: ${r.subtotal:.2f}")
        print(f"  Total (c/30% util + 5% com): ${r.total:.2f}")
        print(f"  Precio unitario: ${r.unit_price:.4f}")