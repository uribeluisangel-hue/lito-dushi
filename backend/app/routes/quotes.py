"""
Rutas de la API para cotizaciones.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import json

from app.database import get_db
from app.models import Paper, Press, Ink, ProductType, ProductFinishing, Laminate, Quote, QuoteItem
from app.schemas import (
    QuoteRequest,
    QuoteCalculateResponse,
    QuoteOptionResult,
    QuoteItemResult,
    CostLineResponse,
    QuoteCreate,
    QuoteResponse,
)
from core.optimizador import optimizar_cotizacion, QuoteRequest as CoreQuoteRequest
from core.calculadora import Paper as CorePaper, Press as CorePress, Ink as CoreInk
from core.calculadora import ProductFinishing as CoreProductFinishing, Laminate as CoreLaminate

router = APIRouter(prefix="/api/v1/quotes", tags=["Cotizaciones"])


@router.post("/calculate", response_model=QuoteCalculateResponse)
def calculate_quote(request: QuoteRequest, db: Session = Depends(get_db)):
    """
    Calcula una cotización sin guardar.
    Prueba todas las combinaciones de papel y devuelve las mejores opciones.
    """
    # Obtener prensa (usar la primera activa)
    press = db.query(Press).filter(Press.is_active == True).first()
    if not press:
        raise HTTPException(status_code=400, detail="No hay prensas configuradas")
    
    # Obtener tinta (usar la primera activa)
    ink = db.query(Ink).filter(Ink.is_active == True).first()
    if not ink:
        raise HTTPException(status_code=400, detail="No hay tintas configuradas")
    
    # Obtener papeles disponibles
    papers = db.query(Paper).filter(Paper.is_active == True).all()
    if not papers:
        raise HTTPException(status_code=400, detail="No hay papeles disponibles")
    
    # Convertir a objetos del core
    core_papers = [
        CorePaper(
            id=p.id,
            name=p.name,
            width_cm=float(p.width_cm),
            height_cm=float(p.height_cm),
            weight_gr=p.weight_gr,
            price_per_sheet=float(p.price_per_sheet),
            absorption_code=p.absorption_code or 1,
        )
        for p in papers
    ]
    
    core_press = CorePress(
        id=press.id,
        name=press.name,
        print_width_cm=float(press.print_width_cm),
        print_height_cm=float(press.print_height_cm),
        grip_cm=float(press.grip_cm),
        gutter_cm=float(press.gutter_cm),
        guide_cm=float(press.cut_guide_cm) if press.cut_guide_cm else 0.5,
        price_per_thousand=float(press.price_per_thousand),
        min_waste_sheets=press.min_waste_sheets,
        waste_percentage=float(press.waste_percentage),
        plate_price=float(press.plate_price),
    )
    
    core_ink = CoreInk(
        id=ink.id,
        name=ink.name,
        price_per_kg=float(ink.price_per_kg),
        consumption_kg_per_thousand=float(ink.consumption_kg_per_thousand),
        minimum_cost=float(ink.minimum_cost),
    )
    
    # Obtener acabados del tipo de producto
    product_type_id = request.items[0].product_type_id if request.items else None
    finishings = []
    if product_type_id:
        db_finishings = db.query(ProductFinishing).filter(
            ProductFinishing.product_type_id == product_type_id,
            ProductFinishing.is_active == True
        ).all()
        finishings = [
            CoreProductFinishing(
                id=f.id,
                name=f.name,
                billing_unit=f.billing_unit,
                price=float(f.price),
                minimum_cost=float(f.minimum_cost),
            )
            for f in db_finishings
        ]
    
    # Obtener laminado si se especificó
    core_laminate = None
    if request.items[0].laminate_id if request.items else None:
        laminate = db.query(Laminate).filter(Laminate.id == request.items[0].laminate_id).first()
        if laminate:
            core_laminate = CoreLaminate(
                id=laminate.id,
                name=laminate.name,
                price_per_sqm=float(laminate.price),
                minimum_cost=float(laminate.minimum_cost),
            )
    
    # Procesar cada renglón
    all_options = []
    recommended_paper_id = None
    
    for item in request.items:
        # Crear solicitud de optimización
        core_request = CoreQuoteRequest(
            pages=item.pages,
            width_cm=float(item.width_cm),
            height_cm=float(item.height_cm),
            colors_front=item.colors_front,
            colors_back=item.colors_back,
            quantities=request.quantities,
            is_vuelta_bandera=item.is_vuelta_bandera,
            finishings=finishings,
            laminate=core_laminate,
            utility_percentage=request.utility_percentage,
            commission_percentage=request.commission_percentage,
        )
        
        # Optimizar
        result = optimizar_cotizacion(core_request, core_papers, core_press, core_ink)
        
        # Convertir a respuesta
        options = []
        for option in result.options:
            quantities_results = []
            for qty in request.quantities:
                r = option.quantities_results[qty]
                quantities_results.append(QuoteItemResult(
                    quantity=qty,
                    pages=item.pages,
                    width_cm=item.width_cm,
                    height_cm=item.height_cm,
                    colors_front=item.colors_front,
                    colors_back=item.colors_back,
                    is_vuelta_bandera=item.is_vuelta_bandera,
                    units_per_sheet=r.imposition.units_per_sheet,
                    orientation=r.imposition.orientation,
                    num_forms=r.num_forms,
                    production_sheets=r.production_sheets,
                    waste_sheets=r.waste_sheets,
                    total_sheets=r.total_sheets,
                    total_plates=r.total_plates,
                    total_press_passes=r.total_press_passes,
                    cost_papel=r.cost_papel,
                    cost_plates=r.cost_plates,
                    cost_press=r.cost_press,
                    cost_ink=r.cost_ink,
                    cost_finishings=r.cost_finishings,
                    cost_laminate=r.cost_laminate,
                    subtotal=r.subtotal,
                    total=r.total,
                    unit_price=r.unit_price,
                    cost_lines=[
                        CostLineResponse(
                            formula=cl.formula,
                            name=cl.name,
                            quantity=cl.quantity,
                            unit=cl.unit,
                            unit_price=cl.unit_price,
                            total=cl.total,
                            is_fixed=cl.is_fixed,
                            is_material=cl.is_material,
                        )
                        for cl in r.cost_lines
                    ],
                ))
            
            options.append(QuoteOptionResult(
                paper_id=option.paper.id,
                paper_name=option.paper.name,
                units_per_sheet=option.imposition_data['units_per_sheet'],
                is_recommended=option.is_recommended,
                quantities_results=quantities_results,
            ))
            
            if option.is_recommended:
                recommended_paper_id = option.paper.id
        
        all_options.extend(options)
    
    return QuoteCalculateResponse(
        request=request,
        options=all_options,
        recommended_paper_id=recommended_paper_id,
    )


@router.post("/", response_model=QuoteResponse)
def create_quote(quote_data: QuoteCreate, db: Session = Depends(get_db)):
    """Guarda una cotización."""
    quote = Quote(
        quote_number=quote_data.quote_number,
        client_id=quote_data.client_id,
        reference=quote_data.reference,
        notes=quote_data.notes,
        utility_percentage=quote_data.utility_percentage,
        commission_percentage=quote_data.commission_percentage,
    )
    db.add(quote)
    db.commit()
    db.refresh(quote)
    return quote


@router.get("/", response_model=List[QuoteResponse])
def list_quotes(
    skip: int = 0,
    limit: int = 100,
    status: str = None,
    db: Session = Depends(get_db)
):
    """Lista las cotizaciones."""
    query = db.query(Quote)
    if status:
        query = query.filter(Quote.status == status)
    return query.order_by(Quote.created_at.desc()).offset(skip).limit(limit).all()


@router.get("/{quote_id}", response_model=QuoteResponse)
def get_quote(quote_id: int, db: Session = Depends(get_db)):
    """Obtiene una cotización por ID."""
    quote = db.query(Quote).filter(Quote.id == quote_id).first()
    if not quote:
        raise HTTPException(status_code=404, detail="Cotización no encontrada")
    return quote