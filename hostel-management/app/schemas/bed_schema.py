from pydantic import BaseModel


class BedCreate(BaseModel):
    bed_number: int
    price_per_month: float
    room_id: int


class BedUpdate(BaseModel):
    price_per_month: float | None = None
    is_available: bool | None = None


class BedResponse(BaseModel):
    id: int
    bed_number: int
    price_per_month: float
    is_available: bool
    room_id: int

    class Config:
        from_attributes = True