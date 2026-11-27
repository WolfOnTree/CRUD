from enum import Enum


class TaskStatus(str, Enum):
    completed = 'completed'
    in_progress = 'in_progress'
    created = 'created'