from typing import Optional

from fastapi import APIRouter, Depends
from starlette import status

from app.schemas.task_schema import TaskResponse, TaskCreate, TaskUpdate, TaskPartialUpdate
from app.service.taskservice import TaskService
from app.core.auth import get_current_user
from app.models.user import User

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_task(
        data: TaskCreate,
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),
):
    return await service.create_task(data.model_dump(), current_user.id)

@router.get(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK
)
async def get_task(
        task_id: int,
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),

):
    return await service.get_task_by_id(task_id, current_user.id)

@router.get(
    "/all",
    response_model=list[TaskResponse],
    status_code=status.HTTP_200_OK
)
async def get_all_tasks(
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),
        task_status: Optional[str] = None,
):
    return await service.get_all_by_status(current_user.id, task_status)

@router.put(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK
)
async def update_task(
        task_id: int,
        data: TaskUpdate,
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),
):
    return await service.update_task(data.model_dump(), task_id, current_user.id)

@router.patch(
    "/",
    response_model=TaskResponse,
    status_code=status.HTTP_200_OK
)
async def update_task(
        task_id: int,
        data: TaskPartialUpdate,
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),
):
    return await service.update_task(data.model_dump(exclude_unset=True), task_id, current_user.id)

@router.delete(
    "/",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_task(
        task_id: int,
        current_user: User = Depends(get_current_user),
        service: TaskService = Depends(TaskService),
):
    return await service.delete_task(task_id, current_user.id)