# Шишиморов Ярослав Сергеевич, группа 221141, вариант 1, лабораторная №8

## Экосистемы Python, их использование

Проект выполнен по методическим указаниям для варианта 1 на повышенный уровень: реализованы три задания средней сложности и два задания повышенной сложности.

### Выполненные задания

| Уровень | № | Задание | Реализация |
|---|---:|---|---|
| Средняя сложность | 1 | Установить Poetry и создать проект | `pyproject.toml`, Poetry script `lab8` |
| Средняя сложность | 3 | Написать простую функцию и тест pytest | `src/lab8_ecosystem/calculator.py`, `tests/test_calculator.py` |
| Средняя сложность | 5 | Структурировать проект с папкой `src` | Пакет `src/lab8_ecosystem` и отдельные слои domain/API/CLI |
| Повышенная сложность | 1 | Реализовать мини-микросервис FastAPI | `src/lab8_ecosystem/api.py`, эндпоинты `/health` и `/calculate` |
| Повышенная сложность | 4 | Создать CLI-утилиту с Poetry | `src/lab8_ecosystem/cli.py`, команда `lab8` |

### Архитектура

Проект использует многослойную структуру:

```text
Лабораторная работа №8/
├── pyproject.toml
├── main.py
├── src/lab8_ecosystem/
│   ├── calculator.py  # доменная логика
│   ├── api.py         # HTTP-слой FastAPI
│   └── cli.py         # CLI-слой argparse
└── tests/
    ├── test_calculator.py
    ├── test_api.py
    └── test_cli.py
```

Такое разделение позволяет переиспользовать одну доменную функцию из HTTP API и CLI, а каждый слой тестировать отдельно.

### Установка и запуск

```bash
poetry install
poetry run pytest
poetry run flake8 src tests
```

CLI:

```bash
poetry run lab8 add 2 3
poetry run lab8 divide 9 2
```

FastAPI:

```bash
poetry run uvicorn lab8_ecosystem.api:app --reload
```

После запуска доступны Swagger UI по адресу `http://127.0.0.1:8000/docs`, проверка состояния по `GET /health`, а вычисление — по `POST /calculate` с JSON:

```json
{"operation": "multiply", "left": 6, "right": 7}
```

### Результат проверки

Набор тестов содержит проверки доменной логики, HTTP API и CLI. Ошибки неизвестной операции и деления на ноль обрабатываются явно и возвращаются клиенту как ошибка 400 в API.
