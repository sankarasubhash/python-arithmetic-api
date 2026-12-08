
from fastapi import FastAPI

from app.api.routes.calculator import router as calculator_router


app = FastAPI(
    title="Python Arithmetic API",
    description=(
        "A REST API providing addition, subtraction, "
        "multiplication, and division operations."
    ),
    version="1.0.0",
)


@app.get("/", tags=["Health"])
def root():
    return {
        "message": "Welcome to Python Arithmetic API",
        "version": "1.0.0",
    }


@app.get("/health", tags=["Health"])
def health_check():
    return {
        "status": "healthy",
    }


@app.get("/api/v1/operations", tags=["Calculator"])
def available_operations():
    return {
        "operations": [
            "addition",
            "subtraction",
            "multiplication",
            "division",
        ]
    }


app.include_router(calculator_router)
