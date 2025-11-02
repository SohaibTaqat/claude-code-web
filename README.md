# TODO Aplication

A simple console-based todo application written in Python.

## Features

- Add new todo items
- List all todos
- Remove todos by ID
- Persistent storage using JSON

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

```bash
# Install dependencies
uv sync
```

## Usage

### Add a todo

```bash
python todo.py add "Buy groceries"
```

### List all todos

```bash
python todo.py list
```

### Remove a todo

```bash
python todo.py remove 1
```

## Data Storage

Todos are stored in a `todos.json` file in the project directory.

## Requirements

- Python 3.8+
