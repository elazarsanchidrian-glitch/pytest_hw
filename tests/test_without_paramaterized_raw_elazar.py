def add(a, b):
    return a + b


def test_add_1():
    assert add(2, 3) == 5


def test_add_2():
    assert add(0, 0) == 0


def test_add_3():
    assert add(-2, 3) == 1


def test_add_4():
    assert add(10, -5) == 5


def test_add_5():
    assert add(2, 4) == 7