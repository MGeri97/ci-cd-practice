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
        app.get_sum("2", 3)


def test_get_sum_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_sum(True, 3)