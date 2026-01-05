# contracts/task_contract.py
from dataclasses import dataclass

@dataclass
class TaskContract:
    id: str
    title: str
    completed: bool
    updated_at: str
    version: int
