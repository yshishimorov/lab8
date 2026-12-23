"""TDD-тесты доменного слоя калькулятора."""

import pytest

from lab8_ecosystem.calculator import calculate


@pytest.mark.parametrize(
    ("operation", "left", "right", "expected"),
    [
        ("add", 2, 3, 5),
        ("subtract", 7, 4, 3),
        ("multiply", 6, 5, 30),
        ("divide", 9, 2, 4.5),
    ],
)
def test_calculate_supported_operations(
    operation: str, left: float, right: float, expected: float
) -> None:
    assert calculate(operation, left, right) == expected


def test_calculate_rejects_unknown_operation() -> None:
    with pytest.raises(ValueError, match="Неизвестная операция"):
        calculate("power", 2, 3)


def test_calculate_rejects_division_by_zero() -> None:
    with pytest.raises(ZeroDivisionError, match="Деление на ноль"):
        calculate("divide", 1, 0)
