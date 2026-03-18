from pydantic import BaseModel
from typing import Optional


class HostelCreate(BaseModel):
    name: str
    location: str


class HostelUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None
    is_active: Optional[bool] = None


class HostelResponse(BaseModel):
    id: int
    name: str
    location: str
    is_active: bool
    owner_id: int

    class Config:
        from_attributes = True