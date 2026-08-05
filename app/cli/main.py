import argparse

from app.runner.runner import Runner
from app.task_loader.loader import TaskLoader
from app.runtime.manager import RuntimeManager

def main():
    parser = argparse.ArgumentParser(prog="agentbench", description="AgentBench CLI")
    subparsers = parser.add_subparsers(dest="command", required=True)
    task_loader = TaskLoader()
    runtime_manager = RuntimeManager()
    runner = Runner(loader=task_loader, manager=runtime_manager)
    

    # run command
    run_parser = subparsers.add_parser("run", help="Run a task")
    run_parser.add_argument("task_name")
    run_parser.set_defaults(func=lambda args: runner.start(args.task_name))

    # list command
    subparsers.add_parser("list", help="List all tasks")

    # create command
    create_parser = subparsers.add_parser("create", help="Create a task")
    create_parser.add_argument("task_name")

    args = parser.parse_args()

    if args.command == "run":
        runner.start(args.task_name)



if __name__ == "__main__":
    main()