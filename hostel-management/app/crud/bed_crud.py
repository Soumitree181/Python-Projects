from sqlalchemy.orm import Session
from app.models.bed import Bed


def create_bed(db: Session, bed):
    db_bed = Bed(**bed.dict())
    db.add(db_bed)
    db.commit()
    db.refresh(db_bed)
    return db_bed


def get_beds(db: Session):
    return db.query(Bed).all()


def get_bed_by_id(db: Session, bed_id: int):
    return db.query(Bed).filter(Bed.id == bed_id).first()


def update_bed(db: Session, bed_id: int, bed_data):
    bed = get_bed_by_id(db, bed_id)

    if not bed:
        return None

    for key, value in bed_data.dict(exclude_unset=True).items():
        setattr(bed, key, value)

    db.commit()
    db.refresh(bed)
    return bed


def delete_bed(db: Session, bed_id: int):
    bed = get_bed_by_id(db, bed_id)

    if not bed:
        return None

    db.delete(bed)
    db.commit()
    return bed