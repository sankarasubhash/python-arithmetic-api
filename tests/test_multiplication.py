from app.operations.multiplication.service import multiply


def test_multiply_positive_numbers():
    assert multiply(10, 20) == 200


def test_multiply_negative_numbers():
    assert multiply(-10, -5) == 50


def test_multiply_decimal_numbers():
    assert multiply(2.5, 2.0) == 5.0


def test_multiply_zero():
    assert multiply(10, 0) == 0