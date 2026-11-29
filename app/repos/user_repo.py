from fastapi import Depends
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.database import get_db
from app.models.user import User


class UserRepo:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def create(self, name: str, email:str, password:str) -> User:
        user = User(name=name, email=email, password=password)
        self.db.add(user)
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def get_by_id(self, user_id: int) -> User | None:
        user = await self.db.execute(select(User).where(User.id == user_id))
        return user.scalar_one_or_none()

    async def get_by_email(self, email: str) -> User | None:
        user = await self.db.execute(select(User).where(User.email == email))
        return user.scalar_one_or_none()

    async def update(self, name: str, email:str, password:str, user_id: int) -> User | None:
        user = await self.get_by_id(user_id)
        if user is None:
            return None
        user.name = name
        user.email = email
        user.password = password
        await self.db.commit()
        await self.db.refresh(user)
        return user

    async def delete(self, user_id: int) -> bool:
        user = await self.get_by_id(user_id)
        if user is None:
            return False
        await self.db.delete(user)
        await self.db.commit()
        return True