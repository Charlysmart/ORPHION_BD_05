from typing import Annotated
from fastapi import APIRouter, Depends
from database.session import get_db
from schema.user import UserIn
from service.user import UserCRUD
from sqlalchemy.ext.asyncio import AsyncSession


user_router = APIRouter(prefix="/user", tags=["User"])
user = UserCRUD()

@user_router.post("/add_user")
async def add_user(userIn: UserIn, db:AsyncSession = Depends(get_db)):
    users = userIn.model_dump()
    print(f"Users Info: {users}")
    stmt = await user.add_user(db, **users)
    return {
        "message" : f"{stmt.name} added to the database with id {stmt.hotel_id}"
    }

@user_router.post("/get_all_user")
async def get_all_users(db:AsyncSession = Depends(get_db)):
    all_users = await user.get_users(db)
    
    if not all_users:
        return {
            "message" : "No user yet"
        }
    return all_users