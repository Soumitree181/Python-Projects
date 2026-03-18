from pydantic import BaseModel, EmailStr
from typing import Optional


# -------------------------
# Create User
# -------------------------
class UserCreate(BaseModel):
    name: str
    email: EmailStr
    password: str
    role_id: int


# -------------------------
# User Login
# -------------------------
class UserLogin(BaseModel):
    email: EmailStr
    password: str


# -------------------------
# Update User
# -------------------------
class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[EmailStr] = None
    role_id: Optional[int] = None
    is_active: Optional[bool] = None


# -------------------------
# User Response
# -------------------------
class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role_id: int
    is_active: bool

    class Config:
        from_attributes = True


# -------------------------
# Token Response (for login)
# -------------------------
class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"