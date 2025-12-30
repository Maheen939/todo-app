# Specification: Phase II - File Persistence

**Version**: 2.0
**Date**: 2025-12-30
**Status**: Draft
**Phase**: II - From CLI to Persistent Storage

## Overview
Extend the todo application to persist tasks to a JSON file, ensuring data survives between program executions.

## User Stories

### US-6: Save Tasks to File
As a user, I want my tasks to be saved to a file so that they persist between program runs.

**Acceptance Criteria:**
- Tasks are saved to `~/.todo/tasks.json` (or platform-specific location)
- File is created automatically if it doesn't exist
- All task data (id, title, description, completed) is preserved
- File is written atomically to prevent corruption

### US-7: Load Tasks from File
As a user, I want my saved tasks to be loaded when I start the application.

**Acceptance Criteria:**
- Tasks are loaded from the persistence file on startup
- If file doesn't exist, start with empty task list
- If file is corrupted, show error and start fresh
- Task IDs continue from the highest existing ID

### US-8: Auto-Save on Changes
As a user, I want tasks to be saved automatically when I add, update, or delete tasks.

**Acceptance Criteria:**
- Every mutation operation triggers a file write
- Save happens after: add, update, delete, complete, incomplete
- No manual save command required

### US-9: Data Backup
As a user, I want to be able to export my tasks to a backup file.

**Acceptance Criteria:**
- Command to export tasks to specified file
- Export format: JSON
- Include timestamp in export

## Data Model

```python
class PersistedTask(Task):
  # Inherits: id, title, description, completed
  pass

class TaskFile:
  version: str  # "2.0"
  tasks: list[PersistedTask]
  last_modified: datetime
```

## CLI Interface

```bash
todo add "Task Title" "Description"     # Auto-saves
todo update <id> "Title" "Description"   # Auto-saves
todo delete <id>                         # Auto-saves
todo complete <id>                       # Auto-saves
todo incomplete <id>                     # Auto-saves
todo export /path/to/backup.json         # Manual export
todo import /path/to/backup.json         # Import from backup
todo clear                               # Delete all tasks
```

## Implementation Notes
- Use `json` module for serialization
- Use `pathlib.Path` for file operations
- Implement `TodoRepository` class for persistence logic
- Location: `~/.todo/tasks.json` (use `platformdirs` for cross-platform)
