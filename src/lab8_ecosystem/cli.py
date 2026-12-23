"""CLI-слой приложения, запускаемый через Poetry script `lab8`."""

from __future__ import annotations

import argparse
import logging
from collections.abc import Sequence

from .calculator import calculate


LOGGER = logging.getLogger(__name__)


def build_parser() -> argparse.ArgumentParser:
    """Создаёт парсер аргументов командной строки."""

    parser = argparse.ArgumentParser(
        prog="lab8",
        description="Выполнение арифметической операции из лабораторной №8",
    )
    parser.add_argument(
        "operation",
        choices=("add", "subtract", "multiply", "divide"),
        help="Операция",
    )
    parser.add_argument("left", type=float, help="Левый операнд")
    parser.add_argument("right", type=float, help="Правый операнд")
    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Включить информационное логирование",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Запускает CLI и возвращает код завершения процесса."""

    parser = build_parser()
    args = parser.parse_args(argv)
    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(levelname)s: %(message)s",
    )

    try:
        result = calculate(args.operation, args.left, args.right)
    except (ValueError, ZeroDivisionError) as error:
        parser.error(str(error))
        return 2

    LOGGER.info("Операция %s выполнена", args.operation)
    print(result)
    return 0


if __name__ == "__main__":
    main()
