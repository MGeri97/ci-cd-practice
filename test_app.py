import app


def test_get_sum():
    assert app.get_sum(2, 3) == 5
    assert app.get_sum(-1, 1) == 0
    assert app.get_sum(0, 0) == 0

