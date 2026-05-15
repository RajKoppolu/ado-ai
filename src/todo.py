#!/usr/bin/env python3
"""Simple TODO CLI using argparse and JSON storage.

Commands:
  add <description>   Add a new task
  list                List tasks

Task storage defaults to a `tasks.json` file in the current working directory.
"""
from __future__ import annotations

import argparse
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import List


@dataclass
class Task:
    id: int
    description: str
    done: bool = False


def load_tasks(path: Path) -> List[Task]:
    if not path.exists():
        return []
    with path.open("r", encoding="utf-8") as f:
        data = json.load(f)
    return [Task(**t) for t in data]


def save_tasks(path: Path, tasks: List[Task]) -> None:
    with path.open("w", encoding="utf-8") as f:
        json.dump([asdict(t) for t in tasks], f, indent=2)


def add_task(path: Path, description: str) -> Task:
    tasks = load_tasks(path)
    next_id = (max((t.id for t in tasks), default=0) + 1) if tasks else 1
    task = Task(id=next_id, description=description)
    tasks.append(task)
    save_tasks(path, tasks)
    return task


def list_tasks(path: Path) -> List[Task]:
    return load_tasks(path)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="todo", description="Simple todo CLI")
    subparsers = parser.add_subparsers(dest="command")

    add_p = subparsers.add_parser("add", help="Add a new task")
    add_p.add_argument("description", type=str, help="Task description")

    list_p = subparsers.add_parser("list", help="List tasks")
    list_p.add_argument("--all", action="store_true", help="Show all tasks (including done)")

    parser.add_argument("--file", "-f", default="tasks.json", help="Path to tasks JSON file")
    return parser


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    tasks_path = Path(args.file)

    if args.command == "add":
        task = add_task(tasks_path, args.description)
        print(f"Added task {task.id}: {task.description}")
        return 0

    if args.command == "list":
        tasks = list_tasks(tasks_path)
        if not tasks:
            print("No tasks found.")
            return 0
        for t in tasks:
            status = "x" if t.done else " "
            print(f"[{status}] {t.id}: {t.description}")
        return 0

    parser.print_help()
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
