from fastapi import HTTPException, status
from sqlalchemy import select, update
from sqlalchemy.ext.asyncio import AsyncSession

from model.room import Room

class RoomCRUD:
    def __init__(self):
        pass
    async def new_room(self, db: AsyncSession, **info):
        new_room = Room(**info)
        db.add(new_room)
        try:
            await db.commit()
            await db.refresh(new_room)
        except Exception as e:
            await db.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to add room")
        return new_room

    async def fetch_room(self, db: AsyncSession):
        rooms_all = await db.execute(select(Room))
        all_rooms = rooms_all.scalars().all()

        if not all_rooms:
            return []
        return all_rooms
        
    async def fetch_custom_room(self, db: AsyncSession, **where):
        room = select(Room)
        for field, value in where.items():
            column = getattr(Room, field, None)
            
            if not column:
                continue
            room = room.where(column == value)
        result = await db.execute(room)
        selected_rooms = result.scalars().all()
        print(f"selected rooms : {selected_rooms}")
        
        if not selected_rooms:
            return False
        return selected_rooms
    
    async def update_room(self, db: AsyncSession, room_id: str, value: bool):
        await db.execute(update(Room).where(Room.room_id == room_id).values(availabilty = value))
        try:
            await db.commit()
        except:
            await db.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=f"Failed to update {value}'s availablity status")
        return True