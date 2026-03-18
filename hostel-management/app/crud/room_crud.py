from sqlalchemy.orm import Session
from app.models.room import Room


def create_room(db: Session, room):
    db_room = Room(**room.dict())
    db.add(db_room)
    db.commit()
    db.refresh(db_room)
    return db_room


def get_rooms(db: Session):
    return db.query(Room).all()


def get_room_by_id(db: Session, room_id: int):
    return db.query(Room).filter(Room.id == room_id).first()


def update_room(db: Session, room_id: int, room_data):
    room = get_room_by_id(db, room_id)

    if not room:
        return None

    for key, value in room_data.dict(exclude_unset=True).items():
        setattr(room, key, value)

    db.commit()
    db.refresh(room)
    return room


def delete_room(db: Session, room_id: int):
    room = get_room_by_id(db, room_id)

    if not room:
        return None

    db.delete(room)
    db.commit()
    return room