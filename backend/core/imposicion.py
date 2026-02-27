"""
Módulo de Imposición - Cálculo de Cabida en Pliegos de Imprenta

Este módulo contiene la lógica para calcular cuántas piezas/páginas caben
en un pliego de papel según las dimensiones de la prensa y el trabajo.
"""

from dataclasses import dataclass
from math import floor


@dataclass
class ImpositionResult:
    """Resultado del cálculo de imposición."""
    units_per_sheet: int          # Piezas/páginas por cara del pliego
    orientation: str              # 'normal' o 'rotada'
    cols: int                     # Columnas en el pliego
    rows: int                     # Filas en el pliego
    efficiency: float             # Porcentaje de aprovechamiento del papel
    print_width_used: float       # Ancho utilizado
    print_height_used: float      # Alto utilizado


def calcular_cabida(
    piece_width: float,
    piece_height: float,
    print_width: float,
    print_height: float,
    gutter: float = 0.6,
    guide: float = 0.5,
) -> ImpositionResult:
    """
    Calcula la cabida óptima (número de piezas que caben) en un pliego.
    
    Args:
        piece_width: Ancho de la pieza/página terminada (cm)
        piece_height: Alto de la pieza/página terminada (cm)
        print_width: Ancho área imprimible de la prensa (cm)
        print_height: Alto área imprimible de la prensa (cm)
        gutter: Medianil entre piezas (cm), default 0.6 cm
        guide: Guías/margen en bordes del pliego (cm), default 0.5 cm
    
    Returns:
        ImpositionResult con la cabida óptima y orientación
    """
    # Área útil restando las guías (2 lados por ancho, 2 lados por alto)
    usable_width = print_width - (2 * guide)
    usable_height = print_height - (2 * guide)
    
    if usable_width <= 0 or usable_height <= 0:
        return ImpositionResult(
            units_per_sheet=0,
            orientation='none',
            cols=0,
            rows=0,
            efficiency=0.0,
            print_width_used=0.0,
            print_height_used=0.0,
        )
    
    # Orientación normal (pieza en su orientación original)
    cols_normal = floor((usable_width + gutter) / (piece_width + gutter))
    rows_normal = floor((usable_height + gutter) / (piece_height + gutter))
    cabida_normal = cols_normal * rows_normal
    
    # Orientación rotada (pieza girada 90°)
    cols_rotated = floor((usable_width + gutter) / (piece_height + gutter))
    rows_rotated = floor((usable_height + gutter) / (piece_width + gutter))
    cabida_rotated = cols_rotated * rows_rotated
    
    # Seleccionar la mejor orientación
    if cabida_normal >= cabida_rotated:
        return ImpositionResult(
            units_per_sheet=cabida_normal,
            orientation='normal',
            cols=cols_normal,
            rows=rows_normal,
            efficiency=calcular_eficiencia(
                cabida_normal, cols_normal, rows_normal,
                piece_width, piece_height, print_width, print_height
            ),
            print_width_used=cols_normal * piece_width + (cols_normal - 1) * gutter,
            print_height_used=rows_normal * piece_height + (rows_normal - 1) * gutter,
        )
    else:
        return ImpositionResult(
            units_per_sheet=cabida_rotated,
            orientation='rotated',
            cols=cols_rotated,
            rows=rows_rotated,
            efficiency=calcular_eficiencia(
                cabida_rotated, cols_rotated, rows_rotated,
                piece_height, piece_width, print_width, print_height
            ),
            print_width_used=cols_rotated * piece_height + (cols_rotated - 1) * gutter,
            print_height_used=rows_rotated * piece_width + (rows_rotated - 1) * gutter,
        )


def calcular_eficiencia(
    cabida: int,
    cols: int,
    rows: int,
    piece_width: float,
    piece_height: float,
    print_width: float,
    print_height: float,
) -> float:
    """
    Calcula el porcentaje de aprovechamiento del área del pliego.
    """
    if cabida == 0:
        return 0.0
    
    # Área de las piezas
    piece_area = cabida * piece_width * piece_height
    
    # Área imprimible
    print_area = print_width * print_height
    
    # Eficiencia
    efficiency = (piece_area / print_area) * 100 if print_area > 0 else 0
    
    return round(efficiency, 2)


def calcular_num_formas(
    total_pages: int,
    pages_per_sheet: int,
) -> int:
    """
    Calcula el número de formas (juegos de planchas únicos) necesarios.
    
    Una forma = un juego de planchas con contenido diferente.
    Se usa cuando el contenido de las páginas es diferente entre formas.
    
    Args:
        total_pages: Total de páginas del producto
        pages_per_sheet: Páginas que caben por pliego (cabida × 2 para tiro+retiro)
    
    Returns:
        Número de formas distintas necesarias
    """
    if total_pages <= 0:
        return 1
    
    if pages_per_sheet <= 0:
        return 1
    
    return (total_pages + pages_per_sheet - 1) // pages_per_sheet  # ceil


def calcular_pliegos(
    copies: int,
    num_forms: int,
    min_waste_per_side: int = 150,
    waste_percentage: float = 0.10,
) -> dict:
    """
    Calcula el número de pliegos de papel necesarios incluyendo merma.
    
    Args:
        copies: Número de ejemplares a producir
        num_forms: Número de formas distintas (cambios de planchas)
        min_waste_per_side: Mínimo de pliegos de merma por cara (default 150)
        waste_percentage: Porcentaje adicional de merma (default 10%)
    
    Returns:
        Dict con pliegos de producción, merma y total
    """
    # Pliegos de producción = copies por cada forma
    production_sheets = copies * num_forms
    
    # Merma por forma: máximo entre fijo y porcentaje
    # Se multiplica por 2 porque es por ambas caras (tiro + retiro)
    waste_fixed = min_waste_per_side * 2
    waste_variable = int(copies * waste_percentage)
    waste_per_form = max(waste_fixed, waste_variable)
    
    # Merma total
    total_waste = waste_per_form * num_forms
    
    # Total de pliegos
    total_sheets = production_sheets + total_waste
    
    return {
        'production_sheets': production_sheets,
        'waste_per_form': waste_per_form,
        'total_waste': total_waste,
        'total_sheets': total_sheets,
    }


def calcular_planchas(
    num_forms: int,
    colors_front: int,
    colors_back: int,
    is_vuelta_bandera: bool = False,
    plate_price: float = 300.0,
) -> dict:
    """
    Calcula el número de planchas y su costo.
    
    REGLA: planchas = num_formas × colores_por_lado
    Excepción: vuelta de bandera → planchas = num_formas × colores_frente
    
    Args:
        num_forms: Número de formas distintas
        colors_front: Colores en el frente
        colors_back: Colores en el reverso
        is_vuelta_bandera: Si usa técnica de vuelta de bandera
        plate_price: Precio por plancha (default $300 MXN)
    
    Returns:
        Dict con número de planchas y costo total
    """
    if is_vuelta_bandera:
        # Vuelta de bandera: mismas planchas para frente y vuelta
        plates_per_form = colors_front
    else:
        # Tiro y retiro regular: planchas separadas para cada lado
        plates_per_form = colors_front + colors_back
    
    total_plates = num_forms * plates_per_form
    total_cost = total_plates * plate_price
    
    return {
        'num_forms': num_forms,
        'plates_per_form': plates_per_form,
        'total_plates': total_plates,
        'total_cost': total_cost,
    }


def calcular_tiros_prensa(
    total_sheets: int,
    colors_back: int,
) -> int:
    """
    Calcula el número total de tiros de prensa.
    
    Args:
        total_sheets: Total de pliegos (con merma)
        colors_back: Colores en el reverso (0 = solo frente)
    
    Returns:
        Número total de tiros (pasadas por la prensa)
    """
    if colors_back > 0:
        # Tiro y retiro: 2 pasadas por pliego
        return total_sheets * 2
    else:
        # Solo frente: 1 pasada por pliego
        return total_sheets


# =============================================
# EJEMPLOS DE USO Y TESTS
# =============================================
if __name__ == "__main__":
    # Ejemplo 1: Página carta en pliego 61×90
    print("=== Ejemplo 1: Página carta (21.6×27.9) en pliego 61×90 ===")
    result = calcular_cabida(21.6, 27.9, 59.0, 88.0, 0.6)
    print(f"Cabida: {result.units_per_sheet} páginas por cara")
    print(f"Orientación: {result.orientation}")
    print(f"Columnas: {result.cols}, Filas: {result.rows}")
    print(f"Eficiencia: {result.efficiency}%")
    print()
    
    # Ejemplo 2: Volante 21×28 en pliego 70×95
    print("=== Ejemplo 2: Volante 21×28 en pliego 70×95 ===")
    result = calcular_cabida(21.0, 28.0, 66.0, 91.0, 0.6)
    print(f"Cabida: {result.units_per_sheet} volantes por cara")
    print(f"Orientación: {result.orientation}")
    print(f"Columnas: {result.cols}, Filas: {result.rows}")
    print(f"Eficiencia: {result.efficiency}%")
    print()
    
    # Ejemplo 3: Cálculo de formas para revista 32 páginas
    print("=== Ejemplo 3: Revista 32 páginas, cabida 8 pág/cara ===")
    pages_per_sheet = 8 * 2  # 8 páginas por cara × 2 caras
    num_forms = calcular_num_formas(32, pages_per_sheet)
    print(f"Formas necesarias: {num_forms}")
    print()
    
    # Ejemplo 4: Pliegos para 1000 revistas
    print("=== Ejemplo 4: 1000 revistas, 2 formas ===")
    pliegos = calcular_pliegos(1000, 2, 150, 0.10)
    print(f"Pliegos de producción: {pliegos['production_sheets']}")
    print(f"Merma por forma: {pliegos['waste_per_form']}")
    print(f"Merma total: {pliegos['total_waste']}")
    print(f"Total pliegos: {pliegos['total_sheets']}")
    print()
    
    # Ejemplo 5: Planchas para interiores de revista
    print("=== Ejemplo 5: Interiores revista 32 páginas, 4+4 colores ===")
    planchas = calcular_planchas(2, 4, 4, False, 300.0)
    print(f"Formas: {planchas['num_forms']}")
    print(f"Planchas por forma: {planchas['plates_per_form']}")
    print(f"Total planchas: {planchas['total_plates']}")
    print(f"Costo planchas: ${planchas['total_cost']:.2f} MXN")
    print()
    
    # Ejemplo 6: Planchas para portada con vuelta de bandera
    print("=== Ejemplo 6: Portada 4 colores, vuelta de bandera ===")
    planchas = calcular_planchas(1, 4, 4, True, 300.0)
    print(f"Formas: {planchas['num_forms']}")
    print(f"Planchas por forma: {planchas['plates_per_form']}")
    print(f"Total planchas: {planchas['total_plates']}")
    print(f"Costo planchas: ${planchas['total_cost']:.2f} MXN")