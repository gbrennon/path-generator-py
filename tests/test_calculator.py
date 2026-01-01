import pytest

from patch_generator import add_integers


def test_add_positive_integers():
    """Test adding two positive integers."""
    assert add_integers(2, 3) == 5


def test_add_positive_and_negative_integers():
    """Test adding a positive and a negative integer."""
    assert add_integers(5, -3) == 2


def test_add_negative_integers():
    """Test adding two negative integers."""
    assert add_integers(-2, -3) == -5


def test_add_zero_to_integer():
    """Test adding zero to an integer."""
    assert add_integers(0, 5) == 5


def test_add_zero_to_zero():
    """Test adding zero to zero."""
    assert add_integers(0, 0) == 0


def test_add_large_integers():
    """Test adding large integers."""
    assert add_integers(100, 200) == 300
