
from typing import Literal

def calculator(
    operation: Literal["add", "subtract", "multiply", "divide"],
    a: float,
    b: float
) -> float:
    """
    Calculator tool

    """
    if operation == "add":
        return a + b
    elif operation == "subtract":
        return a - b
    elif operation == "multiply":
        return a * b
    elif operation == "divide":
        if b == 0:
            raise ValueError("Division by zero is not allowed!")
        return a / b
    else:
        raise ValueError(f"Unknown operation: {operation}. Use add, subtract, multiply, or divide.")