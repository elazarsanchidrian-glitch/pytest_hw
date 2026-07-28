import pytest

def add(a, b):
    return a + b

@pytest.mark.parametrize(
    "a, b, expected",
    [
        (2, 3, 5),
        (0, 0, 0),
        (-2, 3, 1),
        (10, -5, 5),
        (2, 4, 7),
    ]
)
def test_add(a, b, expected):
    assert add(a, b) == expected