"""
Rutas de la API para gestión de prensas/máquinas.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models import Press
from app.schemas import PressCreate, PressResponse

router = APIRouter(prefix="/api/v1/presses", tags=["Prensas"])


@router.get("/", response_model=List[PressResponse])
def list_presses(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    db: Session = Depends(get_db)
):
    """Lista todas las prensas."""
    query = db.query(Press)
    
    if is_active is not None:
        query = query.filter(Press.is_active == is_active)
    
    return query.order_by(Press.name).offset(skip).limit(limit).all()


@router.get("/{press_id}", response_model=PressResponse)
def get_press(press_id: int, db: Session = Depends(get_db)):
    """Obtiene una prensa por ID."""
    press = db.query(Press).filter(Press.id == press_id).first()
    if not press:
        raise HTTPException(status_code=404, detail="Prensa no encontrada")
    return press


@router.post("/", response_model=PressResponse)
def create_press(press: PressCreate, db: Session = Depends(get_db)):
    """Crea una nueva prensa."""
    db_press = Press(**press.model_dump())
    db.add(db_press)
    db.commit()
    db.refresh(db_press)
    return db_press


@router.put("/{press_id}", response_model=PressResponse)
def update_press(press_id: int, press: PressCreate, db: Session = Depends(get_db)):
    """Actualiza una prensa."""
    db_press = db.query(Press).filter(Press.id == press_id).first()
    if not db_press:
        raise HTTPException(status_code=404, detail="Prensa no encontrada")
    
    for key, value in press.model_dump().items():
        setattr(db_press, key, value)
    
    db.commit()
    db.refresh(db_press)
    return db_press


@router.delete("/{press_id}")
def delete_press(press_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) una prensa."""
    db_press = db.query(Press).filter(Press.id == press_id).first()
    if not db_press:
        raise HTTPException(status_code=404, detail="Prensa no encontrada")
    
    db_press.is_active = False
    db.commit()
    return {"message": "Prensa eliminada correctamente"}
