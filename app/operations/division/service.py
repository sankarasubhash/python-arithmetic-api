def divide(num1: float, num2: float) -> float:
    """
    Divide the first number by the second number.

    Args:
        num1: First number.
        num2: Second number.

    Returns:
        Quotient of the two numbers.

    Raises:
        ValueError: If the second number is zero.
    """
    if num2 == 0:
        raise ValueError("Division by zero is not allowed.")

    return num1 / num2