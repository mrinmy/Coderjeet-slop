"""Tests for app module."""

import pytest

from app import add, greet, is_even


class TestAdd:
    """Tests for add()."""

    def test_add_positive(self):
        assert add(2, 3) == 5

    def test_add_negative(self):
        assert add(-1, -1) == -2

    def test_add_zero(self):
        assert add(0, 0) == 0


class TestGreet:
    """Tests for greet()."""

    def test_greet_returns_hello(self):
        assert "Hello" in greet("World")

    def test_greet_includes_name(self):
        assert greet("Alice") == "Hello, Alice!"


class TestIsEven:
    """Tests for is_even()."""

    def test_even_number(self):
        assert is_even(4) is True

    def test_odd_number(self):
        assert is_even(3) is False

    def test_zero(self):
        assert is_even(0) is True
