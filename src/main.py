"""Main entry point for the Todo application."""

from .cli import setup_parser, run_command
from .services import TodoService


def main() -> None:
    """Run the todo application."""
    parser = setup_parser()
    args = parser.parse_args()

    service = TodoService()
    run_command(args, service)
