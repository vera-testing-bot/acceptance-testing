from square import square


def test_square_positive():
    assert square(7) == 49


def test_square_zero():
    assert square(0) == 0
