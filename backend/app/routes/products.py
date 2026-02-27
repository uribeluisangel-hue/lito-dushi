"""
Rutas de la API para gestión de productos y acabados.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models import ProductType, ProductFinishing, Laminate
from app.schemas import (
    ProductTypeCreate, ProductTypeResponse,
    ProductFinishingCreate, ProductFinishingResponse,
    LaminateCreate, LaminateResponse
)

router = APIRouter(prefix="/api/v1/products", tags=["Productos"])


# ==================== PRODUCTOS/TIPOS ====================

@router.get("/", response_model=List[ProductTypeResponse])
def list_product_types(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    category: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lista todos los tipos de producto."""
    query = db.query(ProductType)
    
    if is_active is not None:
        query = query.filter(ProductType.is_active == is_active)
    if category:
        query = query.filter(ProductType.category == category)
    
    return query.order_by(ProductType.name).offset(skip).limit(limit).all()


@router.get("/{product_id}", response_model=ProductTypeResponse)
def get_product_type(product_id: int, db: Session = Depends(get_db)):
    """Obtiene un tipo de producto por ID."""
    product = db.query(ProductType).filter(ProductType.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Tipo de producto no encontrado")
    return product


@router.post("/", response_model=ProductTypeResponse)
def create_product_type(product: ProductTypeCreate, db: Session = Depends(get_db)):
    """Crea un nuevo tipo de producto."""
    db_product = ProductType(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product


@router.put("/{product_id}", response_model=ProductTypeResponse)
def update_product_type(product_id: int, product: ProductTypeCreate, db: Session = Depends(get_db)):
    """Actualiza un tipo de producto."""
    db_product = db.query(ProductType).filter(ProductType.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Tipo de producto no encontrado")
    
    for key, value in product.model_dump().items():
        setattr(db_product, key, value)
    
    db.commit()
    db.refresh(db_product)
    return db_product


@router.delete("/{product_id}")
def delete_product_type(product_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) un tipo de producto."""
    db_product = db.query(ProductType).filter(ProductType.id == product_id).first()
    if not db_product:
        raise HTTPException(status_code=404, detail="Tipo de producto no encontrado")
    
    db_product.is_active = False
    db.commit()
    return {"message": "Tipo de producto eliminado correctamente"}


# ==================== ACABADOS ====================

@router.get("/{product_id}/finishings", response_model=List[ProductFinishingResponse])
def list_finishings(
    product_id: int,
    skip: int = 0,
    limit: int = 100,
    db: Session = Depends(get_db)
):
    """Lista los acabados de un tipo de producto."""
    return db.query(ProductFinishing).filter(
        ProductFinishing.product_type_id == product_id,
        ProductFinishing.is_active == True
    ).order_by(ProductFinishing.sort_order).offset(skip).limit(limit).all()


@router.post("/{product_id}/finishings", response_model=ProductFinishingResponse)
def create_finishing(
    product_id: int,
    finishing: ProductFinishingCreate,
    db: Session = Depends(get_db)
):
    """Crea un nuevo acabado para un producto."""
    # Verificar que existe el producto
    product = db.query(ProductType).filter(ProductType.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Tipo de producto no encontrado")
    
    db_finishing = ProductFinishing(
        product_type_id=product_id,
        **finishing.model_dump()
    )
    db.add(db_finishing)
    db.commit()
    db.refresh(db_finishing)
    return db_finishing


@router.put("/finishings/{finishing_id}", response_model=ProductFinishingResponse)
def update_finishing(finishing_id: int, finishing: ProductFinishingCreate, db: Session = Depends(get_db)):
    """Actualiza un acabado."""
    db_finishing = db.query(ProductFinishing).filter(ProductFinishing.id == finishing_id).first()
    if not db_finishing:
        raise HTTPException(status_code=404, detail="Acabado no encontrado")
    
    for key, value in finishing.model_dump().items():
        setattr(db_finishing, key, value)
    
    db.commit()
    db.refresh(db_finishing)
    return db_finishing


@router.delete("/finishings/{finishing_id}")
def delete_finishing(finishing_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) un acabado."""
    db_finishing = db.query(ProductFinishing).filter(ProductFinishing.id == finishing_id).first()
    if not db_finishing:
        raise HTTPException(status_code=404, detail="Acabado no encontrado")
    
    db_finishing.is_active = False
    db.commit()
    return {"message": "Acabado eliminado correctamente"}


# ==================== LAMINADOS ====================

@router.get("/laminates", response_model=List[LaminateResponse])
def list_laminates(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Lista todos los laminados."""
    query = db.query(Laminate)
    
    if is_active is not None:
        query = query.filter(Laminate.is_active == is_active)
    
    return query.order_by(Laminate.name).offset(skip).limit(limit).all()


@router.get("/laminates/{laminate_id}", response_model=LaminateResponse)
def get_laminate(laminate_id: int, db: Session = Depends(get_db)):
    """Obtiene un laminado por ID."""
    laminate = db.query(Laminate).filter(Laminate.id == laminate_id).first()
    if not laminate:
        raise HTTPException(status_code=404, detail="Laminado no encontrado")
    return laminate


@router.post("/laminates", response_model=LaminateResponse)
def create_laminate(laminate: LaminateCreate, db: Session = Depends(get_db)):
    """Crea un nuevo laminado."""
    db_laminate = Laminate(**laminate.model_dump())
    db.add(db_laminate)
    db.commit()
    db.refresh(db_laminate)
    return db_laminate


@router.put("/laminates/{laminate_id}", response_model=LaminateResponse)
def update_laminate(laminate_id: int, laminate: LaminateCreate, db: Session = Depends(get_db)):
    """Actualiza un laminado."""
    db_laminate = db.query(Laminate).filter(Laminate.id == laminate_id).first()
    if not db_laminate:
        raise HTTPException(status_code=404, detail="Laminado no encontrado")
    
    for key, value in laminate.model_dump().items():
        setattr(db_laminate, key, value)
    
    db.commit()
    db.refresh(db_laminate)
    return db_laminate


@router.delete("/laminates/{laminate_id}")
def delete_laminate(laminate_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) un laminado."""
    db_laminate = db.query(Laminate).filter(Laminate.id == laminate_id).first()
    if not db_laminate:
        raise HTTPException(status_code=404, detail="Laminado no encontrado")
    
    db_laminate.is_active = False
    db.commit()
    return {"message": "Laminado eliminado correctamente"}
