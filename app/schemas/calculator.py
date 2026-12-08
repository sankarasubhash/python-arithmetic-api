
from pydantic import BaseModel, Field


class CalculatorRequest(BaseModel):
    num1: float = Field(
        ...,
        description="First number for the calculation"
    )
    num2: float = Field(
        ...,
        description="Second number for the calculation"
    )


class CalculatorResponse(BaseModel):
    operation: str
    num1: float
    num2: float
    result: float
