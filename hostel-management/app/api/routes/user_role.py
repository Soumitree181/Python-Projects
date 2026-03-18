from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.schemas.userrole_schema import UserRoleCreate, UserRoleResponse, RoleUpdate
from app.crud.userrole_crud import *
from app.database.connection import get_db
from app.core.dependencies import get_current_user
from app.models.user import User

router = APIRouter(prefix="/userrole", tags=["UserRole"])


@router.post("/", response_model=UserRoleResponse)
def create_userrole(
    user: UserRoleCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return create_userrole_service(db, user)

@router.get("/", response_model=list[UserRoleResponse])
def get_all_roles(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return get_roles(db)

@router.get("/{role_id}", response_model=UserRoleResponse)
def get_role(role_id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    role = get_role_by_id(db, role_id)

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    return role

@router.put("/{role_id}", response_model=UserRoleResponse)
def update_role_details(role_id: int, role: RoleUpdate, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    updated_role = update_role(db, role_id, role)

    if not updated_role:
        raise HTTPException(status_code=404, detail="Role not found")

    return updated_role

@router.delete("/{role_id}")
def delete_role_by_id(role_id: int, db: Session = Depends(get_db),current_user: User = Depends(get_current_user)):
    role = delete_role(db, role_id)

    if not role:
        raise HTTPException(status_code=404, detail="Role not found")

    return {"message": "Role deleted successfully"}