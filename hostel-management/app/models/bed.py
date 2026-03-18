from sqlalchemy import Column, Integer, Float, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from app.database.base import Base


class Bed(Base):
    __tablename__ = "beds"

    id = Column(Integer, primary_key=True, index=True)
    bed_number = Column(Integer, nullable=False)

    price_per_month = Column(Float, nullable=False)
    is_available = Column(Boolean, default=True)

    room_id = Column(Integer, ForeignKey("rooms.id"))

    room = relationship("Room", back_populates="beds")