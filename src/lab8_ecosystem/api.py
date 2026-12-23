"""API-слой мини-микросервиса на FastAPI."""

from __future__ import annotations

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from .calculator import calculate


class CalculationRequest(BaseModel):
    """Входная модель запроса на вычисление."""

    operation: str = Field(description="add, subtract, multiply или divide")
    left: float
    right: float


class CalculationResponse(BaseModel):
    """Выходная модель с нормализованным результатом."""

    operation: str
    left: float
    right: float
    result: float


app = FastAPI(
    title="Lab 8 Calculator Service",
    version="0.1.0",
    description="Мини-микросервис для демонстрации экосистемы Python.",
)


@app.get("/health")
def health() -> dict[str, str]:
    """Проверяет доступность сервиса."""

    return {"status": "ok"}


@app.post("/calculate", response_model=CalculationResponse)
def calculate_endpoint(request: CalculationRequest) -> CalculationResponse:
    """Выполняет арифметическую операцию через доменный слой."""

    try:
        result = calculate(request.operation, request.left, request.right)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error
    except ZeroDivisionError as error:
        raise HTTPException(status_code=400, detail=str(error)) from error

    return CalculationResponse(
        operation=request.operation,
        left=request.left,
        right=request.right,
        result=result,
    )
