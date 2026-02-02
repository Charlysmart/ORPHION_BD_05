from sqlalchemy import Column, String, Integer, func, TIMESTAMP, ForeignKey, Boolean
from database.connect import Base

class Booking(Base):
    __tablename__ = "bookings"

    id = Column(Integer, primary_key=True, index=True)
    booked_by = Column(String, ForeignKey("user.hotel_id"), nullable=False)
    room_id = Column(String, ForeignKey("room.room_id"), nullable=False)
    lodging_in = Column(TIMESTAMP(timezone=True), nullable=False)
    duration = Column(Integer, nullable=False)
    checked_in = Column(Boolean, nullable=True, default=False)
    checked_out = Column(Boolean, nullable=True, default=False)
    time_booked = Column(TIMESTAMP(timezone=True), server_default=func.now())
    time_checked_in = Column(TIMESTAMP(timezone=True), nullable=True)
    time_checked_out = Column(TIMESTAMP(timezone=True), nullable=True)
    last_updated = Column(TIMESTAMP(timezone=True), server_default=func.now(), server_onupdate=func.now())