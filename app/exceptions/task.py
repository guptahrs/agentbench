class TaskNotFoundError(Exception):
    """Raised when a task is not found."""
    
    def __init__(self, task_name: str):
        self.task_name = task_name
        super().__init__(f"Task with name '{task_name}' not found.")


class TaskLoadError(Exception):
    """Raised when there is an error loading a task."""
    
    def __init__(self, task_name: str, message: str):
        self.task_name = task_name
        self.message = message
        super().__init__(f"Error loading task '{task_name}': {message}")