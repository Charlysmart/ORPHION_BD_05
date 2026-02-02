from pydantic import BaseModel


class RoomIn(BaseModel):
    room_id: str
    room_type: str
    price: int