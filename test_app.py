import pytest

import app


@pytest.mark.parametrize(
    "num1, num2, expected",
    [(2, 3, 5), (5, 7, 12), (0, 0, 0), (-1, -1, -2), (-5, -5, -10)],
)
def test_get_sum(num1, num2, expected):
    assert app.get_sum(num1, num2) == expected


def test_get_sum_string_raises_type_error():
    with pytest.raises(TypeError):
        app.get_sum("2", 3)  # pyright: ignore[reportArgumentType]


def test_get_sum_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_sum(True, 3)


@pytest.mark.parametrize(
    "num1, num2, expected",
    [(2, 2, 1.0), (10, 5, 2.0), (9, 3, 3.0), (-6, -2, 3.0), (0, 1, 0.0)],
)
def test_get_divide(num1, num2, expected):
    assert app.get_divide(num1, num2) == expected


def test_get_divide_zero_division_error():
    with pytest.raises(ZeroDivisionError):
        app.get_divide(5, 0)


def test_get_divide_string_raises_type_error():
    with pytest.raises(TypeError):
        app.get_divide("10", 2)


def test_get_divide_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_divide(True, 2)


def test_get_divide_bool_raises_type_error_second_argument():
    with pytest.raises(TypeError):
        app.get_divide(2, False)


@pytest.mark.parametrize(
    "num1, num2, expected",
    [(2, 3, 6), (5, 7, 35), (0, 0, 0), (-1, -1, 1), (-5, -5, 25)],
)
def test_get_multiply(num1, num2, expected):
    assert app.get_multiply(num1, num2) == expected


def test_get_multiply_string_raises_type_error():
    with pytest.raises(TypeError):
        app.get_multiply("2", 3)  # pyright: ignore[reportArgumentType]


def test_get_multiply_bool_raises_type_error():
    with pytest.raises(TypeError):
        app.get_multiply(True, 3)
