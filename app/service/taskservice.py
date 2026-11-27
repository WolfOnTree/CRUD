from typing import Optional

from fastapi import Depends, HTTPException

from app.repos.task_repo import TaskRepo
from app.models.task import Task

class TaskService:
    def __init__(self, repo: TaskRepo = Depends(TaskRepo)):
        self.repo = repo

    available_status = ["completed", "in_progress", 'created']

    async def create_task(self, data: dict, user_id: int) -> Task:
        task = await self.repo.create_task(data, user_id)
        return task

    async def get_task_by_id(self, task_id: int, user_id: int) -> Task:
        task = await self.repo.get_by_id(task_id, user_id)
        if task is None:
            raise HTTPException(
                status_code=404,
                detail="Task not found")
        return task

    async def get_all_by_status(self, user_id: int, status: Optional[str] = None) -> list[Task]:
        if status is not None and status not in self.available_status:
            raise HTTPException(status_code=400, detail="not available status")
        tasks = await self.repo.get_all(user_id, status)
        return tasks

    async def update_task(self, data: dict, task_id: int, user_id: int) -> Task:
        task = await self.repo.update(data, task_id, user_id)
        if task is None:
            raise HTTPException(status_code=404, detail="Task not found")
        return task

    async def delete_task(self, task_id: int, user_id) -> None:
        deleted = await self.repo.delete(task_id, user_id)
        if not deleted:
            raise HTTPException(
                status_code=404,
                detail="Task not found")