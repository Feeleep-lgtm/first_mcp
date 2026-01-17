# tests/test_calculator.py
import pytest
from tools.calculator import calculator

def test_add():
    assert calculator("add", 5, 3) == 8.0
    assert calculator("add", -2, 7) == 5.0

def test_subtract():
    assert calculator("subtract", 10, 4) == 6.0

def test_multiply():
    assert calculator("multiply", 6, 7) == 42.0

def test_divide():
    assert calculator("divide", 20, 5) == 4.0

def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        calculator("divide", 10, 0)

def test_invalid_operation():
    with pytest.raises(ValueError, match="Unknown operation"):
        calculator("power", 2, 3)