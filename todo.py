#!/usr/bin/env python3
"""Simple console-based todo application."""

import json
import sys
from pathlib import Path
from typing import List, Dict


TODO_FILE = Path("todos.json")


def load_todos() -> List[Dict[str, str]]:
    """Load todos from JSON file."""
    if not TODO_FILE.exists():
        return []

    with open(TODO_FILE, 'r') as f:
        return json.load(f)


def save_todos(todos: List[Dict[str, str]]) -> None:
    """Save todos to JSON file."""
    with open(TODO_FILE, 'w') as f:
        json.dump(todos, f, indent=2)


def add_todo(description: str) -> None:
    """Add a new todo item."""
    todos = load_todos()
    todo_id = len(todos) + 1
    todos.append({"id": todo_id, "description": description})
    save_todos(todos)
    print(f"Added todo #{todo_id}: {description}")


def list_todos() -> None:
    """List all todo items."""
    todos = load_todos()

    if not todos:
        print("No todos found. Add one with: python todo.py add \"your task\"")
        return

    print("Your todos:")
    for todo in todos:
        print(f"  [{todo['id']}] {todo['description']}")


def remove_todo(todo_id: int) -> None:
    """Remove a todo item by ID."""
    todos = load_todos()

    # Find and remove the todo with the given ID
    original_length = len(todos)
    todos = [t for t in todos if t['id'] != todo_id]

    if len(todos) == original_length:
        print(f"Todo #{todo_id} not found.")
        return

    # Reassign IDs to maintain sequential order
    for idx, todo in enumerate(todos, 1):
        todo['id'] = idx

    save_todos(todos)
    print(f"Removed todo #{todo_id}")


def print_usage() -> None:
    """Print usage information."""
    print("Usage:")
    print("  python todo.py add \"description\"  - Add a new todo")
    print("  python todo.py list                - List all todos")
    print("  python todo.py remove <id>         - Remove a todo by ID")


def main() -> None:
    """Main entry point for the todo application."""
    if len(sys.argv) < 2:
        print_usage()
        sys.exit(1)

    command = sys.argv[1].lower()

    if command == "add":
        if len(sys.argv) < 3:
            print("Error: Please provide a todo description.")
            print("Example: python todo.py add \"Buy groceries\"")
            sys.exit(1)
        description = " ".join(sys.argv[2:])
        add_todo(description)

    elif command == "list":
        list_todos()

    elif command == "remove":
        if len(sys.argv) < 3:
            print("Error: Please provide a todo ID to remove.")
            print("Example: python todo.py remove 1")
            sys.exit(1)
        try:
            todo_id = int(sys.argv[2])
            remove_todo(todo_id)
        except ValueError:
            print(f"Error: '{sys.argv[2]}' is not a valid ID. Please provide a number.")
            sys.exit(1)

    else:
        print(f"Unknown command: {command}")
        print_usage()
        sys.exit(1)


if __name__ == "__main__":
    main()
