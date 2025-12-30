"""Test script for Phase II file persistence features."""

import tempfile
import json
from pathlib import Path
from src.repositories import TodoRepository
from src.services import TodoService


def test_persistence():
    """Test file persistence functionality."""
    print("=" * 60)
    print("TESTING PHASE II - FILE PERSISTENCE")
    print("=" * 60)

    # Use temp directory for testing
    with tempfile.TemporaryDirectory() as tmpdir:
        data_file = Path(tmpdir) / "tasks.json"

        # Create repository and service with temp path
        repo = TodoRepository(custom_path=data_file)
        service = TodoService(repository=repo)

        # Test 1: Add tasks
        print("\n[TEST 1] Adding tasks with auto-save...")
        service.add_task("Learn Python", "Study Python basics")
        service.add_task("Build Todo App", "Use spec-driven development")
        service.add_task("Deploy to Cloud", "")
        print(f"[OK] Added 3 tasks")

        # Verify file exists and has data
        assert data_file.exists(), "Data file should exist"
        with open(data_file) as f:
            data = json.load(f)
        assert len(data["tasks"]) == 3, "Should have 3 tasks saved"
        print(f"[OK] Tasks saved to {data_file}")

        # Test 2: Create new service instance (simulate app restart)
        print("\n[TEST 2] Loading tasks from file (app restart simulation)...")
        repo2 = TodoRepository(custom_path=data_file)
        service2 = TodoService(repository=repo2)
        tasks = service2.get_all_tasks()
        assert len(tasks) == 3, "Should load 3 tasks"
        print(f"[OK] Loaded {len(tasks)} tasks from file")

        # Test 3: Update task
        print("\n[TEST 3] Updating task...")
        service2.update_task(1, "Master Python", "Deep dive")
        print("[OK] Updated task 1")

        # Verify persistence
        repo3 = TodoRepository(custom_path=data_file)
        service3 = TodoService(repository=repo3)
        task = service3.get_task(1)
        assert task.title == "Master Python", "Update should persist"
        print("[OK] Update persisted to file")

        # Test 4: Delete task
        print("\n[TEST 4] Deleting task...")
        service3.delete_task(3)
        print("[OK] Deleted task 3")

        # Test 5: Mark complete
        print("\n[TEST 5] Marking task complete...")
        service3.mark_complete(2)
        print("[OK] Marked task 2 as complete")

        # Test 6: Export functionality
        print("\n[TEST 6] Exporting tasks...")
        export_file = Path(tmpdir) / "backup.json"
        service3.export_to(export_file)
        assert export_file.exists(), "Export file should exist"
        print(f"[OK] Exported to {export_file}")

        # Test 7: Import functionality
        print("\n[TEST 7] Importing tasks...")
        # Clear and reimport
        repo_clear = TodoRepository(custom_path=data_file)
        repo_clear.clear()
        service_clear = TodoService(repository=repo_clear)

        count = service_clear.import_from(export_file)
        assert count == 2, "Should import 2 tasks"
        print(f"[OK] Imported {count} tasks")

        # Test 8: Clear all
        print("\n[TEST 8] Clearing all tasks...")
        count = service_clear.clear_all()
        assert count == 2, "Should clear 2 tasks"
        assert len(service_clear.get_all_tasks()) == 0, "Should have no tasks"
        print(f"[OK] Cleared {count} tasks")

        # Test 9: Data file format
        print("\n[TEST 9] Verifying data file format...")
        with open(data_file) as f:
            data = json.load(f)
        assert "version" in data, "Should have version"
        assert "tasks" in data, "Should have tasks array"
        assert "next_id" in data, "Should have next_id"
        assert "last_modified" in data, "Should have timestamp"
        print(f"[OK] Data format: version={data['version']}")

        print("\n" + "=" * 60)
        print("ALL PERSISTENCE TESTS PASSED!")
        print("=" * 60)


if __name__ == "__main__":
    test_persistence()
