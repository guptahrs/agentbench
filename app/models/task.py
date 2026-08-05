from app.models.base import BaseModel
from pydantic import ConfigDict
from pathlib import Path

from app.enums.task import TaskType

class TaskPaths(BaseModel):
    __immutable_fields__ = {"workspace", "verifier", "instruction", "task_root"}
    task_root: Path
    instruction: Path
    workspace: Path
    verifier: Path
    
class Task(BaseModel):
    model_config = ConfigDict(frozen=True)
    __immutable_fields__ = {"id"}
    id: str
    title: str
    version: str
    difficulty: str
    type: TaskType
    metadata: TaskPaths