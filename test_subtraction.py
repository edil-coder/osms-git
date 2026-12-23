from subtraction import subtract


def test_subtract_positive_numbers():
    assert subtract(10, 5) == 5


def test_subtract_negative_numbers():
    assert subtract(-10, -5) == -5


def test_subtract_zero():
    assert subtract(10, 0) == 10


def test_subtract_larger_number():
    assert subtract(5, 10) == -5