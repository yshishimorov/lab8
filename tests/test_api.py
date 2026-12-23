"""Интеграционные тесты HTTP-слоя мини-микросервиса."""

import pytest

pytest.importorskip("fastapi")

from fastapi.testclient import TestClient  # noqa: E402

from lab8_ecosystem.api import app  # noqa: E402


client = TestClient(app)


def test_health_endpoint() -> None:
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_calculate_endpoint_returns_result() -> None:
    response = client.post(
        "/calculate",
        json={"operation": "multiply", "left": 6, "right": 7},
    )

    assert response.status_code == 200
    assert response.json()["result"] == 42


def test_calculate_endpoint_returns_client_error_for_bad_operation() -> None:
    response = client.post(
        "/calculate",
        json={"operation": "power", "left": 2, "right": 3},
    )

    assert response.status_code == 400
    assert "Неизвестная операция" in response.json()["detail"]
