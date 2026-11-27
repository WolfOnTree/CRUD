from sqlalchemy import Column, String, Integer, Enum as SQLEnum
from sqlalchemy.orm import relationship

from app.models.Base import Base
from app.enums.role import Role


class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False)
    password = Column(String, nullable=False)
    role = Column(SQLEnum(Role), default=Role.user, nullable=False)

    tasks = relationship("Task", back_populates="user", cascade="all, delete-orphan")