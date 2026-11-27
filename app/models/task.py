from sqlalchemy import Column, Integer, String, ForeignKey, Enum as SQLEnum, DateTime, true
from sqlalchemy.orm import relationship

from app.models.Base import Base
from app.enums.task_status import TaskStatus


class Task(Base):
    __tablename__ = 'tasks'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    description = Column(String)
    status = Column(SQLEnum(TaskStatus), default=TaskStatus.created, nullable=False)
    date_time = Column(DateTime(timezone=True))

    user_id = Column(Integer, ForeignKey('users.id'))
    user = relationship("User", back_populates="tasks")
