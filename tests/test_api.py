
import pytest
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_root_endpoint():
    response = client.get("/")

    assert response.status_code == 200
    assert response.json()["message"] == "Welcome to Python Arithmetic API"


def test_health_endpoint():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


def test_available_operations():
    response = client.get("/api/v1/operations")

    assert response.status_code == 200
    assert response.json()["operations"] == [
        "addition",
        "subtraction",
        "multiplication",
        "division",
    ]


@pytest.mark.parametrize(
    "endpoint, num1, num2, operation, expected",
    [
        ("/api/v1/calculator/add", 20, 10, "addition", 30),
        ("/api/v1/calculator/subtract", 20, 10, "subtraction", 10),
        ("/api/v1/calculator/multiply", 20, 10, "multiplication", 200),
        ("/api/v1/calculator/divide", 20, 10, "division", 2),
    ],
)
def test_calculator_endpoints(endpoint, num1, num2, operation, expected):
    response = client.post(
        endpoint,
        json={"num1": num1, "num2": num2},
    )

    assert response.status_code == 200

    data = response.json()

    assert data["operation"] == operation
    assert data["num1"] == num1
    assert data["num2"] == num2
    assert data["result"] == expected


def test_division_by_zero():
    response = client.post(
        "/api/v1/calculator/divide",
        json={"num1": 10, "num2": 0},
    )

    assert response.status_code == 400
    assert response.json()["detail"] == "Division by zero is not allowed."


def test_invalid_input():
    response = client.post(
        "/api/v1/calculator/add",
        json={"num1": "hello", "num2": 10},
    )

    assert response.status_code == 422
