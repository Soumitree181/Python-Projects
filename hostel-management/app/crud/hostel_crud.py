from sqlalchemy.orm import Session
from app.models.hostel import Hostel
from app.schemas.hostel_schema import HostelCreate, HostelUpdate


def create_hostel(db: Session, hostel: HostelCreate, owner_id: int):
    db_hostel = Hostel(**hostel.dict(), owner_id=owner_id)

    db.add(db_hostel)
    db.commit()
    db.refresh(db_hostel)

    return db_hostel


def get_hostels_by_owner(db: Session, owner_id: int):
    return db.query(Hostel).filter(
        Hostel.owner_id == owner_id,
        Hostel.is_active == True
    ).all()


def get_hostel_by_id(db: Session, hostel_id: int):
    return db.query(Hostel).filter(Hostel.id == hostel_id).first()


def update_hostel(db: Session, db_hostel: Hostel, hostel: HostelUpdate):

    for key, value in hostel.dict(exclude_unset=True).items():
        setattr(db_hostel, key, value)

    db.commit()
    db.refresh(db_hostel)

    return db_hostel


def delete_hostel(db: Session, db_hostel: Hostel):
    db.delete(db_hostel)
    db.commit()