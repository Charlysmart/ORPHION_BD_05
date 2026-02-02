from datetime import datetime, timedelta
from sqlalchemy import select, update, desc, and_
from fastapi import HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from model import booking
from model.booking import Booking

class Bookings:
    def __init__(self):
        pass
    async def book_room(self, db: AsyncSession, **info):
        booking = Booking(**info)
        db.add(booking)
        try:
            await db.commit()
            await db.refresh(booking)
        except Exception as e:
            await db.rollback()
            print(f"Error: {e}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to book room")
        return booking
    
    async def check_booked_room(self, db: AsyncSession, room_id: str, lodging_in: datetime, lodging_out: int):
        booking = await db.execute(select(Booking).where(Booking.room_id == room_id))
        result = booking.scalars().all()
        if result:
            print("Result", True)
            new_lodging_out = lodging_in + timedelta(days=float(lodging_out))
            for r in result:
                exitsting_lodging_out = r.lodging_in + timedelta(days=float(r.duration))
                if lodging_in < exitsting_lodging_out and new_lodging_out > r.lodging_in:
                    return True
        print("Result", False)
        return False
    
    async def check_custom_booking(self, db: AsyncSession, hotel_id:str, room_id:str):
        booking = await db.execute(select(Booking).where(and_(Booking.room_id == room_id, Booking.booked_by == hotel_id)).order_by(Booking.time_booked.desc()).limit(1))
        result = booking.scalar_one_or_none()
        print("result: ", result)
        if result:
            return result
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="No user found to the attached room")
    
    async def update_bookings(self, db: AsyncSession, hotel_id:str, room_id:str, **check):
        await db.execute(update(Booking).where(Booking.booked_by == hotel_id and Booking.room_id == room_id).values(**check))
        try:
            await db.commit()
        except:
            await db.rollback()
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to check user")
        return True