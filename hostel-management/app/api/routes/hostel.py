from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.hostel_schema import HostelCreate, HostelResponse, HostelUpdate
from app.crud.hostel_crud import *
from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/hostels", tags=["Hostels"])


# CREATE
@router.post("/", response_model=HostelResponse)
def create_new_hostel(
    hostel: HostelCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_hostel(db, hostel, current_user.id)


# GET ALL (ONLY OWNER DATA)
@router.get("/", response_model=list[HostelResponse])
def get_all_hostels(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_hostels_by_owner(db, current_user.id)


# GET BY ID
@router.get("/{hostel_id}", response_model=HostelResponse)
def get_hostel(
    hostel_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    hostel = get_hostel_by_id(db, hostel_id)

    if not hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")

    if hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    return hostel


# UPDATE
@router.put("/{hostel_id}", response_model=HostelResponse)
def update_hostel_details(
    hostel_id: int,
    hostel: HostelUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_hostel = get_hostel_by_id(db, hostel_id)

    if not db_hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")

    if db_hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    return update_hostel(db, db_hostel, hostel)


# DELETE
@router.delete("/{hostel_id}")
def delete_hostel_by_id(
    hostel_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    db_hostel = get_hostel_by_id(db, hostel_id)

    if not db_hostel:
        raise HTTPException(status_code=404, detail="Hostel not found")

    if db_hostel.owner_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized")

    delete_hostel(db, db_hostel)

    return {"message": "Hostel deleted successfully"}