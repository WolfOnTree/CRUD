
from typing import Optional, List

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.database import get_db
from app.models.task import Task


class TaskRepo:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def create_task(self, data: dict, user_id: int) -> Task:
        task = Task(**data, user_id=user_id)
        self.db.add(task)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    async def get_by_id(self, task_id: int, user_id: int) -> Optional[Task]:
        result = await self.db.execute(select(Task).where(Task.id == task_id, Task.user_id == user_id))
        return result.scalar_one_or_none()

    async def get_all(self, user_id: int, status: Optional[str] = None) -> List[Task]:
        query = select(Task).where(Task.user_id == user_id)

        if status is not None:
            query = query.where(Task.status == status)

        result = await self.db.execute(query)

        return list(result.scalars().all())

    async def update(self, data: dict, task_id: int, user_id: int) -> Optional[Task]:
        task = await self.get_by_id(task_id, user_id)
        if task is None:
            return None
        for key, value in data.items():
            setattr(task, key, value)
        await self.db.commit()
        await self.db.refresh(task)
        return task

    async def delete(self, task_id: int, user_id: int) -> bool:
        task = await self.get_by_id(task_id, user_id)
        if task is None:
            return False
        await self.db.delete(task)
        await self.db.commit()
        return True