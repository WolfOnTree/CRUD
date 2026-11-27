from fastapi import Depends
from sqlalchemy import select, func

from app.database import get_db
from app.models.task import Task


class AnalyticRepo:
    def __init__(self, db = Depends(get_db)):
        self.db = db

    async def get_status_and_cout(self, user_id) -> dict:
        query = (
            select(Task.status, func.count(Task.id))
            .where(Task.user_id == user_id)
            .group_by(Task.status)
        )
        result = await self.db.execute(query)
        statistics = {
            "completed": 0,
            "in_progress": 0,
            "created": 0
        }
        for status, count in result.all():
            statistics[status] = count
        return statistics