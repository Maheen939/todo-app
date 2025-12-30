"""CLI command implementations for the Todo application."""

import argparse
from pathlib import Path
from typing import Optional

from ..services import TodoService


def cmd_add(args: argparse.Namespace, service: TodoService) -> None:
    """Add a new task.

    Args:
        args: Command-line arguments containing title and optional description.
        service: The TodoService instance.
    """
    task = service.add_task(args.title, args.description)
    print(f"Task added: [{task.id}] {task.title}")


def cmd_list(args: argparse.Namespace, service: TodoService) -> None:
    """List all tasks with their status.

    Args:
        args: Command-line arguments (unused for list command).
        service: The TodoService instance.
    """
    tasks = service.get_all_tasks()

    if not tasks:
        print("No tasks yet. Add one with 'todo add \"Task Title\" \"Description\"'")
        return

    print("Tasks:")
    print("-" * 50)
    for task in tasks:
        status = "[x]" if task.completed else "[ ]"
        print(f"{status} [{task.id}] {task.title}")
        if task.description:
            print(f"    {task.description}")
    print("-" * 50)
    total = len(tasks)
    completed = sum(1 for t in tasks if t.completed)
    print(f"Total: {total} | Completed: {completed} | Pending: {total - completed}")


def cmd_update(args: argparse.Namespace, service: TodoService) -> None:
    """Update an existing task.

    Args:
        args: Command-line arguments containing task ID and new values.
        service: The TodoService instance.
    """
    success = service.update_task(
        task_id=args.id,
        title=args.title if args.title else None,
        description=args.description if args.description else None,
    )
    if success:
        task = service.get_task(args.id)
        print(f"Task {args.id} updated: {task.title}")
    else:
        print(f"Error: Task with ID {args.id} not found")


def cmd_delete(args: argparse.Namespace, service: TodoService) -> None:
    """Delete a task.

    Args:
        args: Command-line arguments containing task ID.
        service: The TodoService instance.
    """
    success = service.delete_task(args.id)
    if success:
        print(f"Task {args.id} deleted")
    else:
        print(f"Error: Task with ID {args.id} not found")


def cmd_complete(args: argparse.Namespace, service: TodoService) -> None:
    """Mark a task as complete.

    Args:
        args: Command-line arguments containing task ID.
        service: The TodoService instance.
    """
    success = service.mark_complete(args.id)
    if success:
        task = service.get_task(args.id)
        print(f"Task {args.id} marked as complete: {task.title}")
    else:
        print(f"Error: Task with ID {args.id} not found")


def cmd_incomplete(args: argparse.Namespace, service: TodoService) -> None:
    """Mark a task as incomplete.

    Args:
        args: Command-line arguments containing task ID.
        service: The TodoService instance.
    """
    success = service.mark_incomplete(args.id)
    if success:
        task = service.get_task(args.id)
        print(f"Task {args.id} marked as incomplete: {task.title}")
    else:
        print(f"Error: Task with ID {args.id} not found")


def cmd_export(args: argparse.Namespace, service: TodoService) -> None:
    """Export tasks to a backup file.

    Args:
        args: Command-line arguments containing export file path.
        service: The TodoService instance.
    """
    target_path = Path(args.output)
    service.export_to(target_path)
    print(f"Tasks exported to: {target_path}")


def cmd_import(args: argparse.Namespace, service: TodoService) -> None:
    """Import tasks from a backup file.

    Args:
        args: Command-line arguments containing import file path.
        service: The TodoService instance.
    """
    source_path = Path(args.input)
    if not source_path.exists():
        print(f"Error: File not found: {source_path}")
        return

    count = service.import_from(source_path)
    print(f"Imported {count} tasks from: {source_path}")


def cmd_clear(args: argparse.Namespace, service: TodoService) -> None:
    """Clear all tasks.

    Args:
        args: Command-line arguments (unused).
        service: The TodoService instance.
    """
    if not args.force:
        count = len(service.get_all_tasks())
        print(f"This will delete {count} task(s). Use 'todo clear --force' to confirm.")
        return

    count = service.clear_all()
    print(f"Cleared {count} task(s).")


def setup_parser() -> argparse.ArgumentParser:
    """Set up the argument parser for the todo CLI.

    Returns:
        Configured ArgumentParser instance.
    """
    parser = argparse.ArgumentParser(
        prog="todo",
        description="A simple command-line todo application with persistence",
        epilog="Use 'todo <command> -h' for help on specific commands",
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Add command
    add_parser = subparsers.add_parser("add", help="Add a new task")
    add_parser.add_argument("title", help="Task title")
    add_parser.add_argument("description", nargs="?", default="", help="Task description")

    # List command
    subparsers.add_parser("list", help="List all tasks")

    # Update command
    update_parser = subparsers.add_parser("update", help="Update a task")
    update_parser.add_argument("id", type=int, help="Task ID")
    update_parser.add_argument("title", nargs="?", default=None, help="New task title")
    update_parser.add_argument(
        "description", nargs="?", default=None, help="New task description"
    )

    # Delete command
    delete_parser = subparsers.add_parser("delete", help="Delete a task")
    delete_parser.add_argument("id", type=int, help="Task ID")

    # Complete command
    complete_parser = subparsers.add_parser("complete", help="Mark task as complete")
    complete_parser.add_argument("id", type=int, help="Task ID")

    # Incomplete command
    incomplete_parser = subparsers.add_parser(
        "incomplete", help="Mark task as incomplete"
    )
    incomplete_parser.add_argument("id", type=int, help="Task ID")

    # Export command
    export_parser = subparsers.add_parser("export", help="Export tasks to a file")
    export_parser.add_argument("output", help="Output file path")

    # Import command
    import_parser = subparsers.add_parser("import", help="Import tasks from a file")
    import_parser.add_argument("input", help="Input file path")

    # Clear command
    clear_parser = subparsers.add_parser("clear", help="Clear all tasks")
    clear_parser.add_argument(
        "--force", "-f", action="store_true", help="Force clear without confirmation"
    )

    return parser


def run_command(args: argparse.Namespace, service: TodoService) -> None:
    """Run the appropriate command based on parsed arguments.

    Args:
        args: Parsed command-line arguments.
        service: The TodoService instance.
    """
    commands = {
        "add": cmd_add,
        "list": cmd_list,
        "update": cmd_update,
        "delete": cmd_delete,
        "complete": cmd_complete,
        "incomplete": cmd_incomplete,
        "export": cmd_export,
        "import": cmd_import,
        "clear": cmd_clear,
    }

    command_func = commands.get(args.command)
    if command_func is None:
        print("Error: No command specified. Use 'todo --help' for usage information.")
        return

    command_func(args, service)
