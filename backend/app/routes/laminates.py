"""
Rutas de la API para gestión de laminados/barnices.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models import Laminate
from app.schemas import LaminateCreate, LaminateResponse

router = APIRouter(prefix="/api/v1/laminates", tags=["Laminados"])


@router.get("/", response_model=List[LaminateResponse])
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


@router.get("/{laminate_id}", response_model=LaminateResponse)
def get_laminate(laminate_id: int, db: Session = Depends(get_db)):
    """Obtiene un laminado por ID."""
    laminate = db.query(Laminate).filter(Laminate.id == laminate_id).first()
    if not laminate:
        raise HTTPException(status_code=404, detail="Laminado no encontrado")
    return laminate


@router.post("/", response_model=LaminateResponse)
def create_laminate(laminate: LaminateCreate, db: Session = Depends(get_db)):
    """Crea un nuevo laminado."""
    db_laminate = Laminate(**laminate.model_dump())
    db.add(db_laminate)
    db.commit()
    db.refresh(db_laminate)
    return db_laminate


@router.put("/{laminate_id}", response_model=LaminateResponse)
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


@router.delete("/{laminate_id}")
def delete_laminate(laminate_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) un laminado."""
    db_laminate = db.query(Laminate).filter(Laminate.id == laminate_id).first()
    if not db_laminate:
        raise HTTPException(status_code=404, detail="Laminado no encontrado")
    
    db_laminate.is_active = False
    db.commit()
    return {"message": "Laminado eliminado correctamente"}
