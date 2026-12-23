from addition import add

def test_add_positive_numbers():
    assert add(10, 20) == 30

def test_add_negative_numbers():
    assert add(-5, -3) == -8

def test_add_zero():
    assert add(5, 0) == 5

def test_add_mixed_numbers():
    assert add(-5, 10) == 5