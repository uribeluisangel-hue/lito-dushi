"""
Rutas de la API para gestión de papeles.
"""

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional

from app.database import get_db
from app.models import Paper
from app.schemas import PaperCreate, PaperResponse

router = APIRouter(prefix="/api/v1/papers", tags=["Papeles"])


@router.get("/", response_model=List[PaperResponse])
def list_papers(
    skip: int = 0,
    limit: int = 100,
    is_active: Optional[bool] = None,
    paper_type: Optional[str] = None,
    db: Session = Depends(get_db)
):
    """Lista todos los papeles."""
    query = db.query(Paper)
    
    if is_active is not None:
        query = query.filter(Paper.is_active == is_active)
    if paper_type:
        query = query.filter(Paper.type.ilike(f"%{paper_type}%"))
    
    return query.order_by(Paper.name).offset(skip).limit(limit).all()


@router.get("/{paper_id}", response_model=PaperResponse)
def get_paper(paper_id: int, db: Session = Depends(get_db)):
    """Obtiene un papel por ID."""
    paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not paper:
        raise HTTPException(status_code=404, detail="Papel no encontrado")
    return paper


@router.post("/", response_model=PaperResponse)
def create_paper(paper: PaperCreate, db: Session = Depends(get_db)):
    """Crea un nuevo papel."""
    # Verificar código único
    existing = db.query(Paper).filter(Paper.code == paper.code).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un papel con ese código")
    
    db_paper = Paper(**paper.model_dump())
    db.add(db_paper)
    db.commit()
    db.refresh(db_paper)
    return db_paper


@router.put("/{paper_id}", response_model=PaperResponse)
def update_paper(paper_id: int, paper: PaperCreate, db: Session = Depends(get_db)):
    """Actualiza un papel."""
    db_paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not db_paper:
        raise HTTPException(status_code=404, detail="Papel no encontrado")
    
    # Verificar código único (excluyendo el actual)
    existing = db.query(Paper).filter(
        Paper.code == paper.code,
        Paper.id != paper_id
    ).first()
    if existing:
        raise HTTPException(status_code=400, detail="Ya existe un papel con ese código")
    
    for key, value in paper.model_dump().items():
        setattr(db_paper, key, value)
    
    db.commit()
    db.refresh(db_paper)
    return db_paper


@router.delete("/{paper_id}")
def delete_paper(paper_id: int, db: Session = Depends(get_db)):
    """Elimina (desactiva) un papel."""
    db_paper = db.query(Paper).filter(Paper.id == paper_id).first()
    if not db_paper:
        raise HTTPException(status_code=404, detail="Papel no encontrado")
    
    db_paper.is_active = False
    db.commit()
    return {"message": "Papel eliminado correctamente"}
