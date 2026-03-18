from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.database.base import Base


class Room(Base):
    __tablename__ = "rooms"

    id = Column(Integer, primary_key=True, index=True)
    room_number = Column(String, nullable=False)
    capacity = Column(Integer, nullable=False)

    hostel_id = Column(Integer, ForeignKey("hostels.id"))

    hostel = relationship("Hostel", back_populates="rooms")
    beds = relationship("Bed", back_populates="room", cascade="all, delete")