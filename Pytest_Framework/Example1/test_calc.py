
from unit1 import add, subtract, multiply, divide


def test_addition():
    assert add(10, 20) == 30


def test_subtraction():
    assert subtract(20, 10) == 10


def test_multiplication():
    assert multiply(5, 5) == 25


def test_division():
    assert divide(20, 5) == 4
