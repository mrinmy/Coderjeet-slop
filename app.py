"""Sample module for testing."""


def add(a: int, b: int) -> int:
    """Return the sum of a and b."""
    return a + b


def greet(name: str) -> str:
    """Return a greeting for the given name."""
    return f"Hello, {name}!"


def is_even(n: int) -> bool:
    """Return True if n is even, else False."""
    return n % 2 == 0
