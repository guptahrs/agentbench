from enum import Enum

class TaskType(str, Enum):
    TEXT = "text"
    PYTHON = "python"
    GIT = "git"
    DOCKER = "docker"
    API = "api"