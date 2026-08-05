CLI
    │
    ▼
Runner
    │
    ▼
TaskLoader
    │
    ▼
Task
    │
    ▼
RuntimeManager
    │
    ▼
Runtime Snapshot
    │
    ▼
Verifier (Next)


Task is immutable.
Task always points to the original tasks/ directory.
Runtime is a snapshot under runs/.
Runner orchestrates, it doesn't own business logic.
TaskLoader only loads tasks.
RuntimeManager only prepares execution environments.    