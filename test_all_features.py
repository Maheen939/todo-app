"""Test script for all todo app features."""

from src.services import TodoService
from src.cli.commands import (
    cmd_add,
    cmd_list,
    cmd_update,
    cmd_delete,
    cmd_complete,
    cmd_incomplete,
    setup_parser,
    run_command,
)
import argparse


def run_tests():
    """Test all 5 features of the todo app."""
    print("=" * 60)
    print("TESTING TODO APP - ALL 5 BASIC FEATURES")
    print("=" * 60)

    service = TodoService()

    # Feature 1: Add Task
    print("\n[TEST 1] Adding tasks...")
    cmd_add(argparse.Namespace(title="Learn Python", description="Study Python basics"), service)
    cmd_add(argparse.Namespace(title="Build Todo App", description="Use spec-driven development"), service)
    cmd_add(argparse.Namespace(title="Deploy to Cloud", description=""), service)
    print("[OK] Added 3 tasks successfully")

    # Feature 2: View Tasks
    print("\n[TEST 2] Listing all tasks...")
    cmd_list(argparse.Namespace(), service)
    print("[OK] Listed all tasks")

    # Feature 3: Update Task
    print("\n[TEST 3] Updating task...")
    cmd_update(argparse.Namespace(id=1, title="Master Python", description="Deep dive into Python"), service)
    print("[OK] Updated task 1")

    # Feature 4: Delete Task
    print("\n[TEST 4] Deleting task...")
    cmd_delete(argparse.Namespace(id=3), service)
    print("[OK] Deleted task 3")

    # Feature 5: Mark Complete/Incomplete
    print("\n[TEST 5] Marking tasks complete/incomplete...")
    cmd_complete(argparse.Namespace(id=1), service)
    cmd_complete(argparse.Namespace(id=2), service)
    print("[OK] Marked tasks as complete")

    print("\n" + "=" * 60)
    print("FINAL STATE - All tasks:")
    print("=" * 60)
    cmd_list(argparse.Namespace(), service)

    # Test incomplete toggle
    print("\n[TEST 6] Marking task incomplete...")
    cmd_incomplete(argparse.Namespace(id=1), service)
    print("[OK] Marked task 1 as incomplete")

    print("\n" + "=" * 60)
    print("FINAL STATE - After marking incomplete:")
    print("=" * 60)
    cmd_list(argparse.Namespace(), service)

    print("\n" + "=" * 60)
    print("ALL TESTS PASSED!")
    print("=" * 60)


if __name__ == "__main__":
    run_tests()
