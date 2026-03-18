from pydantic import BaseModel


class RoomCreate(BaseModel):
    room_number: str
    capacity: int
    hostel_id: int


class RoomUpdate(BaseModel):
    room_number: str | None = None
    capacity: int | None = None


class RoomResponse(BaseModel):
    id: int
    room_number: str
    capacity: int
    hostel_id: int

    class Config:
        from_attributes = True