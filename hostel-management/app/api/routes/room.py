from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.room_schema import RoomCreate, RoomResponse, RoomUpdate
from app.crud.room_crud import *
from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/rooms", tags=["Rooms"])


@router.post("/", response_model=RoomResponse)
def create(room: RoomCreate,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    return create_room(db, room)


@router.get("/", response_model=list[RoomResponse])
def get_all(db: Session = Depends(get_db),
            current_user: User = Depends(get_current_user)):

    return get_rooms(db)


@router.get("/{room_id}", response_model=RoomResponse)
def get_one(room_id: int,
            db: Session = Depends(get_db),
            current_user: User = Depends(get_current_user)):

    room = get_room_by_id(db, room_id)

    if not room:
        raise HTTPException(status_code=404, detail="Room not found")

    return room


@router.put("/{room_id}", response_model=RoomResponse)
def update(room_id: int,
           room: RoomUpdate,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    updated = update_room(db, room_id, room)

    if not updated:
        raise HTTPException(status_code=404, detail="Room not found")

    return updated


@router.delete("/{room_id}")
def delete(room_id: int,
           db: Session = Depends(get_db),
           current_user: User = Depends(get_current_user)):

    deleted = delete_room(db, room_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Room not found")

    return {"message": "Room deleted"}