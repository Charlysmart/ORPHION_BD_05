from sqlalchemy import Column, String, Integer, func, TIMESTAMP, Boolean
from database.connect import Base

class Room(Base):
    __tablename__ = "room"

    id = Column(Integer, primary_key=True, index=True)
    room_id = Column(String, unique=True, index=True, nullable=False)
    room_type = Column(String, index=True, nullable=False)
    price = Column(Integer, nullable=False)
    availabilty = Column(Boolean, nullable=True, default=True)
    time_created = Column(TIMESTAMP(timezone=True), server_default=func.now())
    last_updated = Column(TIMESTAMP(timezone=True), server_default=func.now(), server_onupdate=func.now())