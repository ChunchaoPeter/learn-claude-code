"""
test_utils.py - Unit tests for demo_pkg.utils.
"""

import pytest
from demo_pkg.utils import add, subtract, multiply, divide


class TestAdd:
    def test_positive_numbers(self):
        assert add(2, 3) == 5

    def test_negative_numbers(self):
        assert add(-1, -4) == -5

    def test_mixed_sign(self):
        assert add(-3, 7) == 4

    def test_floats(self):
        assert add(1.5, 2.5) == 4.0

    def test_zero(self):
        assert add(0, 0) == 0


class TestSubtract:
    def test_positive_numbers(self):
        assert subtract(10, 4) == 6

    def test_negative_result(self):
        assert subtract(3, 8) == -5

    def test_floats(self):
        assert subtract(5.5, 2.5) == 3.0

    def test_zero(self):
        assert subtract(0, 0) == 0


class TestMultiply:
    def test_positive_numbers(self):
        assert multiply(3, 4) == 12

    def test_with_zero(self):
        assert multiply(99, 0) == 0

    def test_negative_numbers(self):
        assert multiply(-2, -5) == 10

    def test_mixed_sign(self):
        assert multiply(-3, 4) == -12

    def test_floats(self):
        assert multiply(2.0, 3.5) == 7.0


class TestDivide:
    def test_exact_division(self):
        assert divide(10, 2) == 5.0

    def test_float_result(self):
        assert divide(7, 2) == 3.5

    def test_negative_dividend(self):
        assert divide(-9, 3) == -3.0

    def test_negative_divisor(self):
        assert divide(9, -3) == -3.0

    def test_both_negative(self):
        assert divide(-8, -4) == 2.0

    def test_divide_by_zero_raises(self):
        with pytest.raises(ValueError, match="Cannot divide by zero"):
            divide(5, 0)
