
from fastapi import APIRouter, HTTPException

from app.schemas.calculator import (
    CalculatorRequest,
    CalculatorResponse,
)
from app.operations.addition.service import add
from app.operations.subtraction.service import subtract
from app.operations.multiplication.service import multiply
from app.operations.division.service import divide


router = APIRouter(
    prefix="/api/v1/calculator",
    tags=["Calculator"],
)


@router.post("/add", response_model=CalculatorResponse)
def addition(request: CalculatorRequest):
    result = add(request.num1, request.num2)

    return CalculatorResponse(
        operation="addition",
        num1=request.num1,
        num2=request.num2,
        result=result,
    )


@router.post("/subtract", response_model=CalculatorResponse)
def subtraction(request: CalculatorRequest):
    result = subtract(request.num1, request.num2)

    return CalculatorResponse(
        operation="subtraction",
        num1=request.num1,
        num2=request.num2,
        result=result,
    )


@router.post("/multiply", response_model=CalculatorResponse)
def multiplication(request: CalculatorRequest):
    result = multiply(request.num1, request.num2)

    return CalculatorResponse(
        operation="multiplication",
        num1=request.num1,
        num2=request.num2,
        result=result,
    )


@router.post("/divide", response_model=CalculatorResponse)
def division(request: CalculatorRequest):
    try:
        result = divide(request.num1, request.num2)
    except ValueError as exc:
        raise HTTPException(
            status_code=400,
            detail=str(exc),
        ) from exc

    return CalculatorResponse(
        operation="division",
        num1=request.num1,
        num2=request.num2,
        result=result,
    )
