
from app.operations.subtraction.service import subtract


def test_subtract_positive_numbers():
    assert subtract(20, 10) == 10


def test_subtract_negative_numbers():
    assert subtract(-10, -5) == -5


def test_subtract_decimal_numbers():
    assert subtract(5.5, 2.5) == 3.0


def test_subtract_zero():
    assert subtract(10, 0) == 10
