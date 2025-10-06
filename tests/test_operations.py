"""
Unit tests for operation classes.

This module contains comprehensive tests for all arithmetic operations.
"""

import pytest
from app.operation.operations import Addition, Subtraction, Multiplication, Division


class TestAddition:
    """Test cases for Addition operation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.addition = Addition()
    
    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 8),
        (0, 0, 0),
        (-5, 3, -2),
        (5, -3, 2),
        (-5, -3, -8),
        (5.5, 2.5, 8.0),
        (0.1, 0.2, 0.3),
        (1000000, 2000000, 3000000),
        (-1000000, -2000000, -3000000)
    ])
    def test_addition_with_various_inputs(self, a, b, expected):
        """Test addition with various input combinations."""
        result = self.addition.execute(a, b)
        assert result == pytest.approx(expected)
    
    def test_addition_with_floats(self):
        """Test addition with floating point numbers."""
        result = self.addition.execute(1.1, 2.2)
        assert result == pytest.approx(3.3)
    
    def test_addition_with_large_numbers(self):
        """Test addition with very large numbers."""
        result = self.addition.execute(1e10, 2e10)
        assert result == pytest.approx(3e10)


class TestSubtraction:
    """Test cases for Subtraction operation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.subtraction = Subtraction()
    
    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 2),
        (0, 0, 0),
        (-5, 3, -8),
        (5, -3, 8),
        (-5, -3, -2),
        (5.5, 2.5, 3.0),
        (0.3, 0.1, 0.2),
        (1000000, 500000, 500000),
        (-1000000, -500000, -500000)
    ])
    def test_subtraction_with_various_inputs(self, a, b, expected):
        """Test subtraction with various input combinations."""
        result = self.subtraction.execute(a, b)
        assert result == pytest.approx(expected)
    
    def test_subtraction_with_floats(self):
        """Test subtraction with floating point numbers."""
        result = self.subtraction.execute(3.3, 1.1)
        assert result == pytest.approx(2.2)
    
    def test_subtraction_same_numbers(self):
        """Test subtraction of identical numbers."""
        result = self.subtraction.execute(42, 42)
        assert result == 0


class TestMultiplication:
    """Test cases for Multiplication operation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.multiplication = Multiplication()
    
    @pytest.mark.parametrize("a, b, expected", [
        (5, 3, 15),
        (0, 5, 0),
        (5, 0, 0),
        (-5, 3, -15),
        (5, -3, -15),
        (-5, -3, 15),
        (2.5, 4, 10.0),
        (0.5, 0.4, 0.2),
        (1000, 1000, 1000000),
        (-1000, -1000, 1000000)
    ])
    def test_multiplication_with_various_inputs(self, a, b, expected):
        """Test multiplication with various input combinations."""
        result = self.multiplication.execute(a, b)
        assert result == pytest.approx(expected)
    
    def test_multiplication_by_zero(self):
        """Test multiplication by zero."""
        result = self.multiplication.execute(42, 0)
        assert result == 0
    
    def test_multiplication_by_one(self):
        """Test multiplication by one."""
        result = self.multiplication.execute(42, 1)
        assert result == 42


class TestDivision:
    """Test cases for Division operation."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.division = Division()
    
    @pytest.mark.parametrize("a, b, expected", [
        (6, 3, 2),
        (10, 2, 5),
        (-6, 3, -2),
        (6, -3, -2),
        (-6, -3, 2),
        (7.5, 2.5, 3.0),
        (1, 4, 0.25),
        (1000000, 1000, 1000),
        (0, 5, 0)
    ])
    def test_division_with_various_inputs(self, a, b, expected):
        """Test division with various input combinations."""
        result = self.division.execute(a, b)
        assert result == pytest.approx(expected)
    
    def test_division_by_zero_raises_error(self):
        """Test that division by zero raises ZeroDivisionError."""
        with pytest.raises(ZeroDivisionError, match="Cannot divide by zero"):
            self.division.execute(5, 0)
    
    def test_division_zero_by_number(self):
        """Test division of zero by a number."""
        result = self.division.execute(0, 5)
        assert result == 0
    
    def test_division_same_numbers(self):
        """Test division of identical numbers."""
        result = self.division.execute(42, 42)
        assert result == 1
    
    @pytest.mark.parametrize("dividend", [5, -5, 10.5, -10.5])
    def test_division_by_zero_with_various_dividends(self, dividend):
        """Test division by zero with various dividend values."""
        with pytest.raises(ZeroDivisionError):
            self.division.execute(dividend, 0)