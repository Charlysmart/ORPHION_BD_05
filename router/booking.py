from datetime import datetime, timezone
from fastapi import APIRouter, Depends, HTTPException, status
from database.session import get_db
from schema.booking import BookingIn
from service.bookings import Bookings
from sqlalchemy.ext.asyncio import AsyncSession

from service.room import RoomCRUD
from service.user import UserCRUD


booking_router = APIRouter(prefix="/bookings", tags=["Bookings"])
book = Bookings()
user = UserCRUD()
rooms = RoomCRUD()

@booking_router.post("/book_room")
async def book_room(bookIn: BookingIn, db: AsyncSession = Depends(get_db)):
    bookings = bookIn.model_dump()
    check_user = await user.get_custom_users(db, bookings["booked_by"])
    if not check_user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    check_exist_room = await rooms.fetch_custom_room(db, room_id = bookings["room_id"])
    if not check_exist_room:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{bookings["room_id"]} not in database")
    check_room = await rooms.fetch_custom_room(db, **{"room_id" : bookings["room_id"], "availabilty" : True})
    if not check_room:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{bookings["room_id"]} not available")
    room = await book.check_booked_room(db, bookings["room_id"], bookings["lodging_in"], bookings["duration"])
    if room:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{bookings["room_id"]} booked already")
    if bookings["checked_in"]:
        bookings["time_checked_in"] = datetime.now(timezone.utc)
    new_booking = await book.book_room(db, **bookings)
    return {
        "message" : f"{new_booking.room_id} booked"
    }


@booking_router.get("/get_room")
async def book_room(room_id: str, lodging_in: str, duration: int, db: AsyncSession = Depends(get_db)):
    lodge_date = datetime.strptime(lodging_in, "%d-%m-%Y")
    lodge_date = lodge_date.replace(tzinfo=timezone.utc)
    print(db, room_id, lodge_date, duration)
    room = await book.check_booked_room(db, room_id, lodge_date, duration)
    if room:
        return {
            "message" : f"{room_id} booked already"
        }
    return {
        "message" : f"{room_id} available"
    }

@booking_router.patch("/update_booking")
async def update_booking(room_id:str, hotel_id: str, db:AsyncSession = Depends(get_db)):
    check_booking = await book.check_custom_booking(db, hotel_id, room_id)
    if check_booking:
        if check_booking.checked_in and check_booking.checked_out:
            return {
                "message" : f"{hotel_id} already checked out"
            }
        elif check_booking.checked_in and not check_booking.checked_out:
            check_out = await book.update_bookings(db, hotel_id, room_id, checked_out = True, time_checked_out = datetime.now(timezone.utc))
            if check_out:
                await rooms.update_room(db, room_id, True)
                return {
                    "message" : f"{hotel_id} checked out"
                }
        elif not check_booking.checked_in:
            check_in = await book.update_bookings(db, hotel_id, room_id, checked_in = True, time_checked_in = datetime.now(timezone.utc))
            if check_in:
                await rooms.update_room(db, room_id, False)
                return {
                    "message" : f"{hotel_id} checked in"
                }