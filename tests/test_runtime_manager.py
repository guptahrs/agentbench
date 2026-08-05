from app.task_loader.loader import TaskLoader
from app.runtime.manager import RuntimeManager


def test_create_runtime_from_task():
    # 1. Load actual hello-world task
    loader = TaskLoader()
    task = loader.load_task("hello-world")

    # 2. Create runtime snapshot
    manager = RuntimeManager()
    runtime_path = manager.create(task)

    # 3. Runtime session should exist
    assert runtime_path.is_dir()

    # 4. Snapshot should contain instruction
    assert (runtime_path / "instruction.md").is_file()

    # 5. Snapshot should contain task metadata
    assert (runtime_path / "task.yaml").is_file()

    # 6. Runtime workspace should exist
    assert (runtime_path / "workspace").is_dir()