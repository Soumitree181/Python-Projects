from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


class UserRoleCreate(BaseModel):
    name: str
    description: str
    is_active: bool

class RoleUpdate(BaseModel):
    name: str | None = None
    description: str | None = None
    is_active: bool | None = None    


class UserRoleResponse(BaseModel):
    id: int
    name: str
    description: str | None
    is_active: bool
    created_at: datetime | None
    updated_at: datetime | None

    class Config:
        from_attributes = True