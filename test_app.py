import pytest

import app


@pytest.mark.parametrize("num1, num2, expected", [
    (2, 3, 5),
    (5, 7, 12),
    (0, 0, 0),
    (-1, -1, -2),
    (-5, -5, -10)
])

def test_get_sum(num1, num2, expected):
    assert app.get_sum(num1, num2) == expected

def test_get_sum_string_raises_type_error():
    with pytest.raises(TypeError):
        app.get_sum("2", 3)  # pyright: ignore[reportArgumentType]


def test_get_sum_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_sum(True, 3)

@pytest.mark.parametrize("num1, num2, expected", [
    (2, 3, 6),
    (5, 7, 35),
    (0, 0, 0),
    (-1, -1, 1),
    (-5, -5, 25)
])
def test_get_multiply(num1, num2, expected):
    assert app.get_multiply(num1, num2) == expected

def test_get_multiply_string_raises_type_error():
    with pytest.raises(TypeError):
        app.get_multiply("2", 3)  # pyright: ignore[reportArgumentType]

def test_get_multiply_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_multiply(True, 3)