from datetime import datetime

from pydantic import BaseModel, Field

from app.enums.task_status import TaskStatus

class TaskCreate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=255)
    status: TaskStatus | None = None
    date_time: datetime | None = None


class TaskUpdate(BaseModel):
    name: str = Field(min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=255)
    status: TaskStatus
    date_time: datetime | None = None

class TaskPartialUpdate(BaseModel):
    name: str | None = Field(default=None, min_length=3, max_length=50)
    description: str | None = Field(default=None, min_length=3, max_length=255)
    status: TaskStatus | None = None
    date_time: datetime | None = None

class TaskResponse(BaseModel):
    id: int
    name: str | None
    description: str | None
    status: TaskStatus
    date_time: datetime | None = None