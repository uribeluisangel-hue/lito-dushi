"""
Litho - Motor de Cálculo para Cotización de Imprenta

Módulos:
- imposicion: Cálculo de cabida y distribución en pliegos
- calculadora: Cálculo de costos por componente
- optimizador: Selección óptima de combinaciones papel/prensa
"""

from .imposicion import calcular_cabida, ImpositionResult
from .calculadora import calcular_costo_renglon, CostLine, RenglonResult
from .optimizador import optimizar_cotizacion, QuoteOption

__all__ = [
    "calcular_cabida",
    "ImpositionResult",
    "calcular_costo_renglon",
    "CostLine",
    "RenglonResult",
    "optimizar_cotizacion",
    "QuoteOption",
]