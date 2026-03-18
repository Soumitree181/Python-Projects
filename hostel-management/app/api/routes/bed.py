from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.bed_schema import BedCreate, BedResponse, BedUpdate
from app.crud.bed_crud import *
from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/beds", tags=["Beds"])


@router.post("/", response_model=BedResponse)
def create(bed: BedCreate,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    return create_bed(db, bed)


@router.get("/", response_model=list[BedResponse])
def get_all(db: Session = Depends(get_db),
            current_user: User = Depends(get_current_user)):

    return get_beds(db)


@router.get("/{bed_id}", response_model=BedResponse)
def get_one(bed_id: int,
            db: Session = Depends(get_db),
            current_user: User = Depends(get_current_user)):

    bed = get_bed_by_id(db, bed_id)

    if not bed:
        raise HTTPException(status_code=404, detail="Bed not found")

    return bed


@router.put("/{bed_id}", response_model=BedResponse)
def update(bed_id: int,
           bed: BedUpdate,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    updated = update_bed(db, bed_id, bed)

    if not updated:
        raise HTTPException(status_code=404, detail="Bed not found")

    return updated


@router.delete("/{bed_id}")
def delete(bed_id: int,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    deleted = delete_bed(db, bed_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Bed not found")

    return {"message": "Bed deleted"}