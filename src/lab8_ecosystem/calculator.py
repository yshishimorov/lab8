"""Доменный слой: безопасные арифметические операции."""

from __future__ import annotations

from typing import Callable


Operation = Callable[[float, float], float]


def add(left: float, right: float) -> float:
    """Складывает два числа."""

    return left + right


def subtract(left: float, right: float) -> float:
    """Вычитает правый операнд из левого."""

    return left - right


def multiply(left: float, right: float) -> float:
    """Умножает два числа."""

    return left * right


def divide(left: float, right: float) -> float:
    """Делит левый операнд на правый."""

    if right == 0:
        raise ZeroDivisionError("Деление на ноль невозможно")
    return left / right


OPERATIONS: dict[str, Operation] = {
    "add": add,
    "subtract": subtract,
    "multiply": multiply,
    "divide": divide,
}


def calculate(operation: str, left: float, right: float) -> float:
    """Выполняет операцию по имени.

    При неизвестном имени выбрасывает понятное исключение.
    """

    try:
        handler = OPERATIONS[operation]
    except KeyError as error:
        available = ", ".join(sorted(OPERATIONS))
        message = (
            f"Неизвестная операция: {operation}. "
            f"Доступны: {available}"
        )
        raise ValueError(message) from error
    return handler(left, right)
