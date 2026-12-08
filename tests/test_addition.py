from app.operations.addition.service import add


def test_add_positive_numbers():
    assert add(10, 20) == 30


def test_add_negative_numbers():
    assert add(-10, -5) == -15


def test_add_decimal_numbers():
    assert add(2.5, 3.5) == 6.0


def test_add_zero():
    assert add(10, 0) == 10