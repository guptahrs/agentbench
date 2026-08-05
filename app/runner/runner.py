
import pathlib

from app.runtime.manager import RuntimeManager
from app.task_loader.loader import TaskLoader
from app.models.task import Task
from app.exceptions.runtime import RuntimeWorkspaceError
from app.utils.file import read_txt_file

class Runner:
    
    def __init__(self, loader: TaskLoader, manager: RuntimeManager):
        self.loader = loader
        self.manager = manager
    
    def start(self, task_name: str)-> pathlib.Path:
        """
        Input: task_name: str
        Output: pathlib.Path
        Start the runner for the specified task."""
        task = self._load_task(task_name)
        runtime_path = self._prepare_runtime(task)
        instruction_content = self._display_instruction(runtime_path)
        print(f"Instruction for task '{task_name}':\n{instruction_content}")
        self._wait_for_completion()
        return runtime_path
    
    
    def _load_task(self, task_name: str) -> Task:
        """
        Input: task_name: str
        Output: Task
        Load the task by its name."""
        task = self.loader.load_task(task_name)
        return task
    
    
    def _prepare_runtime(self, task: Task) -> pathlib.Path:
        """
        Input: task: Task
        Output: pathlib.Path
        Prepare the runtime environment for the given task."""
        runtime_session_path = self.manager.create(task)
        return runtime_session_path
    
    
    def _display_instruction(self, runtime_path: pathlib.Path):
        """
        Input: runtime_path: pathlib.Path
        Output: None
        Display the instruction for the task from the runtime environment."""
        instruction_file = runtime_path / "instruction.md"
        if not instruction_file.is_file():
            raise RuntimeWorkspaceError(runtime_path.name, "Instruction file does not exist")
        
        instruction_content = read_txt_file(instruction_file)
        return instruction_content

    
    def _wait_for_completion(self):
        """
        Input: None
        Output: None
        Wait for the task to be completed by the user."""
        input("Press Enter when you have completed the task...")