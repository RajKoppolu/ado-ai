# ado-ai

This repository contains a small Python CLI skeleton for a to-do list.

Files added:

- `src/todo.py`: A minimal CLI using `argparse` to add and list tasks and storing them in `tasks.json`.
- `tasks.json`: Initial empty task storage (JSON array).
- `requirements.txt`: Notes that no external dependencies are required.

Usage examples:

Add a task:

```
python -m src.todo add "Buy milk"
```

List tasks:

```
python -m src.todo list
```
