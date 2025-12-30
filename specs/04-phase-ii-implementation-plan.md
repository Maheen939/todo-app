# Implementation Plan: Phase II - File Persistence

**Based on**: specs/03-phase-ii-file-persistence.md
**Generated**: 2025-12-30

## Task Breakdown

### Task 1: Create TodoRepository Class (src/repositories/__init__.py, todo_repository.py)
- [ ] Create `/src/repositories` folder with `__init__.py`
- [ ] Define `TodoRepository` class
- [ ] Implement `_file_path: Path` attribute
- [ ] Implement `_ensure_file_exists()` method
- [ ] Implement `save_tasks(tasks: list[Task]) -> None`
- [ ] Implement `load_tasks() -> list[Task]`
- [ ] Handle JSON decoding errors gracefully
- [ ] Handle file not found errors

### Task 2: Update TodoService for Persistence (src/services/todo_service.py)
- [ ] Add `_repository: TodoRepository` attribute
- [ ] Update `__init__` to accept optional repository
- [ ] Call `load_tasks()` on initialization
- [ ] Call `save_tasks()` after each mutation:
  - `add_task()`
  - `update_task()`
  - `delete_task()`
  - `mark_complete()`
  - `mark_incomplete()`

### Task 3: Add Export/Import Commands (src/cli/commands.py)
- [ ] Implement `cmd_export(args, service)` function
- [ ] Implement `cmd_import(args, service)` function
- [ ] Implement `cmd_clear(args, service)` function
- [ ] Add export parser to setup_parser()
- [ ] Add import parser to setup_parser()
- [ ] Add clear parser to setup_parser()

### Task 4: Update CLI Package Exports (src/cli/__init__.py)
- [ ] Export `cmd_export`
- [ ] Export `cmd_import`
- [ ] Export `cmd_clear`
- [ ] Export `run_command` updates

### Task 5: Update run_command Router (src/cli/commands.py)
- [ ] Add export, import, clear to commands dict
- [ ] Handle edge cases

## Dependencies
- Use standard library `json` (no external deps)
- Use `pathlib.Path` for file paths
- Optional: `platformdirs` for cross-platform config dir

## File Locations
- Linux/Mac: `~/.todo/tasks.json`
- Windows: `%APPDATA%\.todo\tasks.json`
