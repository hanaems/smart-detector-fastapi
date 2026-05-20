from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
import models, schemas

router = APIRouter(prefix="/captures", tags=["Captures"])

# GET /captures/ — toutes les captures
@router.get("/", response_model=list[schemas.CaptureResponse])
def get_captures(db: Session = Depends(get_db)):
    return db.query(models.Capture).all()

# GET /captures/{id} — une capture par ID
@router.get("/{capture_id}", response_model=schemas.CaptureResponse)
def get_capture(capture_id: int, db: Session = Depends(get_db)):
    capture = db.query(models.Capture).filter(models.Capture.id == capture_id).first()
    if not capture:
        raise HTTPException(status_code=404, detail="Capture non trouvée")
    return capture

# GET /captures/user/{user_id} — captures d'un user
@router.get("/user/{user_id}", response_model=list[schemas.CaptureResponse])
def get_user_captures(user_id: int, db: Session = Depends(get_db)):
    return db.query(models.Capture).filter(models.Capture.user_id == user_id).all()

# POST /captures/ — créer une capture
@router.post("/", response_model=schemas.CaptureResponse, status_code=201)
def create_capture(capture: schemas.CaptureCreate, db: Session = Depends(get_db)):
    db_capture = models.Capture(**capture.dict())
    db.add(db_capture)
    db.commit()
    db.refresh(db_capture)
    return db_capture

# PUT /captures/{id} — modifier une capture
@router.put("/{capture_id}", response_model=schemas.CaptureResponse)
def update_capture(capture_id: int, capture: schemas.CaptureBase, db: Session = Depends(get_db)):
    db_capture = db.query(models.Capture).filter(models.Capture.id == capture_id).first()
    if not db_capture:
        raise HTTPException(status_code=404, detail="Capture non trouvée")
    for key, value in capture.dict(exclude_unset=True).items():
        setattr(db_capture, key, value)
    db.commit()
    db.refresh(db_capture)
    return db_capture

# DELETE /captures/{id} — supprimer une capture
@router.delete("/{capture_id}")
def delete_capture(capture_id: int, db: Session = Depends(get_db)):
    db_capture = db.query(models.Capture).filter(models.Capture.id == capture_id).first()
    if not db_capture:
        raise HTTPException(status_code=404, detail="Capture non trouvée")
    db.delete(db_capture)
    db.commit()
    return {"message": "Capture supprimée avec succès"}
