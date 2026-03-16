from sqlalchemy.orm import Session
from app.models.user_role import UserRole
from app.schemas.userrole_schema import UserRoleCreate


def get_role_by_id(db: Session, role_id: int):
    return db.query(UserRole).filter(UserRole.id == role_id).first()


def create_userrole_service(db: Session, user_role: UserRoleCreate):
    
    db_user_role = UserRole(
        name=user_role.name,
        description=user_role.description,
        is_active=user_role.is_active
    )

    db.add(db_user_role)
    db.commit()
    db.refresh(db_user_role)

    return db_user_role

def get_roles(db: Session):
    return db.query(UserRole).all()

def update_role(db: Session, role_id: int, role_data):
    role = db.query(UserRole).filter(UserRole.id == role_id).first()

    if not role:
        return None

    if role_data.name is not None:
        role.name = role_data.name

    if role_data.description is not None:
        role.description = role_data.description

    if role_data.is_active is not None:
        role.is_active = role_data.is_active

    db.commit()
    db.refresh(role)

    return role

def delete_role(db: Session, role_id: int):
    role = db.query(UserRole).filter(UserRole.id == role_id).first()

    if not role:
        return None

    db.delete(role)
    db.commit()

    return role