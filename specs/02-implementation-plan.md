# Implementation Plan: Todo App Basic Features

**Based on**: specs/01-basic-features.md
**Generated**: 2025-12-30

## Task Breakdown

### Task 1: Project Structure Setup
- [ ] Create `/src` folder with `__init__.py`
- [ ] Create `models/` folder with `__init__.py` and `task.py`
- [ ] Create `services/` folder with `__init__.py` and `todo_service.py`
- [ ] Create `cli/` folder with `__init__.py` and `commands.py`

### Task 2: Data Model (models/task.py)
- [ ] Define `Task` dataclass with id, title, description, completed
- [ ] Add type hints
- [ ] Add docstrings

### Task 3: Todo Service (services/todo_service.py)
- [ ] Create `TodoService` class
- [ ] Implement `_tasks: list[Task]` storage
- [ ] Implement `_next_id: int` counter
- [ ] Implement `add_task(title: str, description: str) -> Task`
- [ ] Implement `get_all_tasks() -> list[Task]`
- [ ] Implement `get_task(task_id: int) -> Task | None`
- [ ] Implement `update_task(task_id: int, title: str, description: str) -> bool`
- [ ] Implement `delete_task(task_id: int) -> bool`
- [ ] Implement `mark_complete(task_id: int) -> bool`
- [ ] Implement `mark_incomplete(task_id: int) -> bool`

### Task 4: CLI Interface (cli/commands.py)
- [ ] Create `add` command function
- [ ] Create `list` command function
- [ ] Create `update` command function
- [ ] Create `delete` command function
- [ ] Create `complete` command function
- [ ] Create `incomplete` command function
- [ ] Create argument parser setup

### Task 5: Entry Point (__main__.py)
- [ ] Import CLI commands
- [ ] Set up main entry point
- [ ] Handle command routing

### Task 6: Main Module (main.py)
- [ ] Create main application runner
- [ ] Set up argument parsing

## Implementation Order
1. Task 1 → Task 2 → Task 3 → Task 4 → Task 5 → Task 6
2. Each task builds on previous, follow order for dependencies

## Code Generation Prompts
Use Claude Code with these specifications to generate each component.
