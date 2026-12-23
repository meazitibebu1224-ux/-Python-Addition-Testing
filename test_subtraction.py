from subtraction import subtract

def test_subtract_positive_numbers():
    assert subtract(30, 10) == 20

def test_subtract_negative_numbers():
    assert subtract(-5, -3) == -2

def test_subtract_zero():
    assert subtract(10, 0) == 10

def test_subtract_mixed_numbers():
    assert subtract(-5, 10) == -15
