"""
Basic exercise functions for beginners.

These implementations are intentionally straightforward and readable.
If you add new exercises, keep the style consistent and the behavior
unsurprising.
"""
from __future__ import annotations
from typing import Iterable, Sequence, Any


# Public API surface exported by this module
__all__ = [
    "add",
    "subtract",
    "multiply",
    "divide",
    "is_even",
    "is_odd",
    "max_of_two",
    "min_of_two",
    "greet",
    "sum_list",
    "average",
    "reverse_string",
    "is_palindrome",
    "factorial",
    "fibonacci",
    "square",
    "cube",
    "abs_value",
    "power",
]


# --- Arithmetic basics -----------------------------------------------------

def add(a: Any, b: Any):
    """Return the sum of a and b using Python's built-in addition.

    Supports numbers and any objects that implement the + operator (like strings).
    """
    return a + b


def subtract(a: Any, b: Any):
    """Return a - b."""
    return a - b


def multiply(a: Any, b: Any):
    """Return a * b."""
    return a * b


def divide(a: Any, b: Any):
    """Return a / b.

    Note: Will raise ZeroDivisionError if b is zero, consistent with Python.
    """
    return a / b


def square(n: Any):
    """Return n squared."""
    return n * n


def cube(n: Any):
    """Return n cubed."""
    return n * n * n


def power(base: Any, exp: int):
    """Return base raised to the power exp."""
    return base ** exp


def abs_value(n: Any):
    """Return the absolute value of n."""
    return abs(n)


# --- Parity and simple predicates -----------------------------------------

def is_even(n: int) -> bool:
    """Return True if n is an even integer, False otherwise.

    Works with any type that supports modulo by 2.
    """
    return n % 2 == 0


def is_odd(n: int) -> bool:
    """Return True if n is an odd integer, False otherwise."""
    return n % 2 != 0


# --- Comparisons -----------------------------------------------------------

def max_of_two(a: Any, b: Any):
    """Return the larger of a and b."""
    return a if a >= b else b


def min_of_two(a: Any, b: Any):
    """Return the smaller of a and b."""
    return a if a <= b else b


# --- Collections -----------------------------------------------------------

def sum_list(values: Iterable[float]) -> float:
    """Return the sum of an iterable of numbers.

    The iterable can be a list, tuple, or any other iterable producing numbers.
    """
    return sum(values)


def average(values: Sequence[float]) -> float:
    """Return the arithmetic mean of a non-empty sequence of numbers.

    Raises ZeroDivisionError for an empty sequence, matching Python behavior.
    """
    return sum(values) / len(values)


# --- Strings ---------------------------------------------------------------

def greet(name: str) -> str:
    """Return a friendly greeting for the given name."""
    return f"Hello, {name}!"


def reverse_string(s: str) -> str:
    """Return the reverse of the given string."""
    return s[::-1]


def is_palindrome(s: str) -> bool:
    """Return True if s reads the same forwards and backwards.

    The check is case-insensitive and ignores non-alphanumeric characters
    to make the function useful for common phrases.
    """
    normalized = "".join(ch.lower() for ch in s if ch.isalnum())
    return normalized == normalized[::-1]


# --- Recursion/loops -------------------------------------------------------

def factorial(n: int) -> int:
    """Return n! (factorial of n) for n >= 0.

    Raises ValueError if n is negative.
    """
    if n < 0:
        raise ValueError("factorial is not defined for negative numbers")
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n: int) -> int:
    """Return the n-th Fibonacci number (0-indexed): 0, 1, 1, 2, 3, ...

    For n < 0, raises ValueError.
    """
    if n < 0:
        raise ValueError("fibonacci is not defined for negative indices")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a
