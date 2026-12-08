import pytest

from app.operations.division.service import divide


def test_divide_positive_numbers():
    assert divide(20, 10) == 2


def test_divide_negative_numbers():
    assert divide(-20, -5) == 4


def test_divide_decimal_numbers():
    assert divide(5.5, 2.0) == 2.75


def test_divide_by_zero():
    with pytest.raises(ValueError, match="Division by zero"):
        divide(10, 0)