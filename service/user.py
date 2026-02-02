from typing import Annotated
from unittest import result
from fastapi import Depends, HTTPException, status
from sqlalchemy import select
from database.session import get_db
from model.user import User
from utils.generate_username import generate_username
from sqlalchemy.ext.asyncio import AsyncSession

class UserCRUD:
    def __init__(self):
        pass
    async def add_user(self, db: AsyncSession, **info):
        user_info = info.copy()
        
        while True:
            hotel_id = generate_username()
            check_id = await db.execute(select(User.id).where(User.hotel_id == hotel_id))
            result = check_id.scalar_one_or_none()
            if not result:
                break
        user_info["hotel_id"] = hotel_id
        add_user = User(**user_info)
        db.add(add_user)
        try:
            await db.commit()
            await db.refresh(add_user)
        except Exception as e:
            await db.rollback()
            print(f"Error: {e}")
            raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail="Failed to add user")
        return add_user
    
    async def get_users(self, db: AsyncSession):
        all_users = await db.execute(select(User))
        result = all_users.scalars().all()

        if not result:
            return None
        return result
    
    async def get_custom_users(self, db: AsyncSession, hotel_id: str):
        all_users = await db.execute(select(User).where(User.hotel_id == hotel_id))
        result = all_users.scalar_one_or_none()

        if not result:
            return False
        return result