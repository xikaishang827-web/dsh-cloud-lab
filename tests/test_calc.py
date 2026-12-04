import pytest

from dsh_lab.calc import add, fib, normalize_name


def test_add():
    assert add(2, 3) == 5


def test_fib():
    assert [fib(i) for i in range(7)] == [0, 1, 1, 2, 3, 5, 8]


def test_fib_negative():
    with pytest.raises(ValueError):
        fib(-1)


def test_normalize_name():
    assert normalize_name("  zhang_san ") == "Zhang San"
