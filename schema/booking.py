from datetime import datetime
from pydantic import BaseModel


class BookingIn(BaseModel):
    booked_by: str
    room_id: str
    lodging_in: datetime
    duration: int
    checked_in: bool

class BookingOut(BaseModel):
    room_id: str
    lodging_in: datetime