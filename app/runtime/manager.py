import pathlib
from uuid import uuid4
import shutil
import time

from app.models.task import Task
from app.exceptions.runtime import RuntimeCreationError, RuntimeWorkspaceError

class RuntimeManager:
    
    def create(self, task: Task) -> pathlib.Path:
        """
        Input: task: Task
        Output: pathlib.Path
        Responsibility: Create a runtime environment for the given task.
        """
        # Implementation for creating the runtime environment (not shown)
        
        runtime_path = self._create_runtime_directory(task.id)
        runtime_session = self._copy_task_snapshot(task, runtime_path)
        return runtime_session
    
    def cleanup(self) -> None:
        """
        Input: None
        Output: None
        Responsibility: Clean up the runtime environment for the given task.
        """
        # Implementation for cleaning up the runtime environment (not shown)
        pass
    
    
    def _create_runtime_directory(self, task_name: str) -> pathlib.Path:
        """
        Input: task_name: str
        Output: pathlib.Path
        Responsibility: Create a directory for the runtime environment of the given task.
        """
        try:
            runs_task_path = pathlib.Path(f"runs/{task_name}")
            if not runs_task_path.is_dir():
                runs_task_path.mkdir(parents=True, exist_ok=True)
            session_id = self._create_session_id()
            runtime_session_path =  runs_task_path / session_id
            runtime_session_path.mkdir(parents=True, exist_ok=True)
            return runtime_session_path

        except Exception as e:
            raise RuntimeCreationError(task_name, f"Failed to create runtime directory: {str(e)}")
    

    def _check_workspace_exists(self, workspace_path: pathlib.Path):
        """
        Input: workspace_path: pathlib.Path
        Output: None
        Responsibility: Check if the workspace directory exists for the given task.
        """
        if not workspace_path.is_dir():
            raise RuntimeWorkspaceError(workspace_path.name, "Workspace directory does not exist")

        
    def _copy_task_snapshot(self,task: Task,runtime_path: pathlib.Path) -> pathlib.Path:
        """
        Copy the complete task snapshot into the runtime directory.

        Snapshot includes:
        - instruction.md
        - task.yaml
        - workspace/
        """

        try:
            # Ensure runtime directory exists
            runtime_path.mkdir(parents=True, exist_ok=True)


            # Copy instruction.md
            shutil.copy2(
                task.metadata.task_root / "instruction.md",
                runtime_path / "instruction.md"
            )

            # Copy task.yaml
            shutil.copy2(
                task.metadata.task_root / "task.yaml",
                runtime_path / "task.yaml"
            )

            # Copy workspace directory
            shutil.copytree(
                task.metadata.workspace,
                runtime_path / "workspace"
            )

            return runtime_path

        except Exception as e:
            raise RuntimeCreationError(
                task.id,
                f"Failed to prepare runtime snapshot: {e}"
            )
            
                 
    def _create_session_id(self)-> str:
        """
        Input: None
        Output: str
        Create a unique session ID for the runtime environment.
        """
        timestamp = int(time.time())
        unique_id = uuid4().hex
        session_id = f"{timestamp}_{unique_id}"
        return session_id
        