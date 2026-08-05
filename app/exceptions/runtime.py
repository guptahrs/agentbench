class RuntimeCreationError(Exception):
    """Raised when a runtime cannot be created."""
    
    def __init__(self, task_name: str, message: str):
        self.task_name = task_name
        self.message = message
        super().__init__(f"{self.message} for task '{self.task_name}'.")
    

class RuntimeWorkspaceError(Exception):
    """Raised when the workspace for a runtime cannot be found."""
    
    def __init__(self, task_name: str, message: str):
        self.task_name = task_name
        self.message = message
        super().__init__(f"{self.message} for task '{self.task_name}'.")