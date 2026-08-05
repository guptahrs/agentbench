import pathlib
from pydantic import ValidationError

from app.exceptions.task import TaskNotFoundError, TaskLoadError
from app.models.task import Task, TaskPaths
from app.utils.yaml import load_yaml_file

class TaskLoader:

    def load_task(self, task_name: str) -> Task:
        """Load a task by its name."""
        task_dir = self._find_task_directory(task_name)
        # Load the task from the directory (implementation not shown)
        task = self._build_task(task_dir)
        return task

    def _find_task_directory(self, task_name: str)-> pathlib.Path:
        """Find the directory of the task by its name."""
        task_dir = pathlib.Path("tasks") / task_name
        if not task_dir.exists():
            raise TaskNotFoundError(task_name)
        return task_dir

    def _build_task(self, task_dir: pathlib.Path) -> Task:
        """Load the task from the specified directory."""
        metadata = self._read_task_metadata(task_dir)
        try:
            task_paths = self._create_task_paths(task_dir)
        except Exception as e:
            raise TaskLoadError(task_dir.name, f"Failed to create task metadata: {str(e)}")
        metadata["metadata"] = task_paths
        task = self._create_task_instance(metadata)
        return task

    def _read_task_metadata(self, task_dir: pathlib.Path) -> dict:
        """Read the metadata of the task from its directory."""
        meta_file = task_dir / "task.yaml"
        if not meta_file.is_file():
            raise TaskLoadError(task_dir.name, "Metadata file 'task.yaml' not found.")
        
        yaml_data = load_yaml_file(meta_file)
        return yaml_data
    
    def _create_task_paths(self, task_dir: pathlib.Path) -> TaskPaths:
        """Create a metadata dictionary for the task."""
        return  TaskPaths(
            task_root=task_dir,
            instruction=task_dir / "instruction.md",
            workspace=task_dir / "workspace",
            verifier=task_dir / "verifier"
         )
         
         
    
    def _create_task_instance(self, metadata: dict) -> Task:
        """Create a Task instance from the metadata."""
        try:
            return Task(**metadata)
        except ValidationError as e:
            raise TaskLoadError(metadata.get("title", "unknown"), str(e))
        
        
        
        