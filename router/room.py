from logging import DEBUG
from typing import Annotated
from fastapi import APIRouter, Depends, HTTPException, status
from database.session import get_db
from sqlalchemy.ext.asyncio import AsyncSession
from schema.room import RoomIn
from service.room import RoomCRUD


room_router = APIRouter(prefix="/rooms", tags=["Rooms"])
room = RoomCRUD()

@room_router.post("/add_room")
async def add_room(roomIn: RoomIn, db:AsyncSession = Depends(get_db)):
    rooms = roomIn.model_dump()
    check_room = await room.fetch_custom_room(db, room_id = roomIn.room_id)
    if check_room:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=f"{rooms["room_id"]} already exists")
    add_room = await room.new_room(db, **rooms)
    return {
        "message" : f"{add_room.room_id} added to the database"
    }

@room_router.get("/fetch_room")
async def fetch_rooms(db:AsyncSession = Depends(get_db)):
    all_rooms = await room.fetch_room(db)
    if not all_rooms:
        return {
            "message" : "No room recorded"
        }
    return all_rooms

@room_router.get("/available_rooms")
async def available_rooms(available: bool, db:AsyncSession = Depends(get_db)):
    available_rooms = await room.fetch_custom_room(db, availabilty = available)
    if not available_rooms:
        return {"No room unavailable"}
    return available_rooms