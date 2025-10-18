"""Tests for Exercise 01: Python Basics

These tests are intentionally failing until you complete the TODOs in
`exercises/01_basics/task.py`.
"""

from pathlib import Path
import importlib.util
import types


def _load_task_module() -> types.ModuleType:
    root = Path(__file__).resolve().parents[1]
    task_path = root / "exercises" / "01_basics" / "task.py"
    spec = importlib.util.spec_from_file_location("exercise_01_task", str(task_path))
    if spec is None or spec.loader is None:
        raise RuntimeError("Could not load exercise task module")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)  # type: ignore[assignment]
    return module


def test_add_basic():
    task = _load_task_module()
    assert task.add(2, 3) == 5


def test_add_negatives():
    task = _load_task_module()
    assert task.add(-1, -2) == -3


def test_is_even_true_false_cases():
    task = _load_task_module()
    assert task.is_even(2) is True
    assert task.is_even(3) is False
