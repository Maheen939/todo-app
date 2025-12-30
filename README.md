# Todo App - Spec-Driven Development

A command-line todo application built using spec-driven development methodology with Claude Code.

## Project Overview

This project demonstrates the evolution from a simple CLI application to a distributed cloud-native AI system. Phase I focuses on building a basic in-memory todo console application.

## Features

- **Add Task**: Create tasks with title and description
- **View Tasks**: List all tasks with status indicators
- **Update Task**: Modify task details
- **Delete Task**: Remove tasks by ID
- **Mark Complete/Incomplete**: Track task progress

## Technology Stack

- **UV** - Package manager
- **Python 3.13+** - Programming language
- **Claude Code** - AI-powered development
- **Spec-Kit Plus** - Spec-driven development methodology

## Setup Instructions

```bash
# Navigate to project directory
cd todo-app

# Install dependencies
uv sync

# Run the application
uv run python -m src

# Or use the todo command after installation
uv run todo --help
```

## Usage

```bash
# Add a task
uv run python -m src add "Task Title" "Task Description"

# List all tasks
uv run python -m src list

# Update a task
uv run python -m src update <id> "New Title" "New Description"

# Delete a task
uv run python -m src delete <id>

# Mark complete
uv run python -m src complete <id>

# Mark incomplete
uv run python -m src incomplete <id>
```

## Project Structure

```
todo-app/
├── src/
│   ├── __init__.py
│   ├── __main__.py
│   ├── main.py
│   ├── models/
│   │   ├── __init__.py
│   │   └── task.py
│   ├── services/
│   │   ├── __init__.py
│   │   └── todo_service.py
│   └── cli/
│       ├── __init__.py
│       └── commands.py
├── specs/
│   └── 01-basic-features.md
├── specs-history/
│   └── spec-*.md
├── CONSTITUTION.md
├── CLAUDE.md
├── pyproject.toml
└── README.md
```

## Development Process

This project follows spec-driven development:

1. **Write Spec**: Create detailed specifications in `/specs`
2. **Generate Plan**: Create implementation plan
3. **Break Tasks**: Divide into atomic tasks
4. **Implement**: Use Claude Code to generate code
5. **Audit Trail**: Store all specs in `/specs-history`

## License

MIT
