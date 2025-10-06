"""
Unit tests for calculation classes.

This module contains comprehensive tests for calculation management.
"""

import pytest
from app.calculation.calculation import Calculation, CalculationFactory, CalculationHistory
from app.operation.operations import Addition, Subtraction, Multiplication, Division


class TestCalculation:
    """Test cases for Calculation class."""
    
    def test_calculation_initialization(self):
        """Test calculation initialization."""
        addition = Addition()
        calc = Calculation(5, 3, addition)
        
        assert calc.a == 5
        assert calc.b == 3
        assert calc.operation == addition
        assert calc.result is None
    
    def test_calculation_execute(self):
        """Test calculation execution."""
        addition = Addition()
        calc = Calculation(5, 3, addition)
        
        result = calc.execute()
        assert result == 8
        assert calc.result == 8
    
    def test_calculation_execute_cached(self):
        """Test that calculation result is cached."""
        addition = Addition()
        calc = Calculation(5, 3, addition)
        
        result1 = calc.execute()
        result2 = calc.execute()
        
        assert result1 == result2 == 8
        assert calc.result == 8
    
    @pytest.mark.parametrize("a, b, operation_class, expected", [
        (10, 5, Addition, 15),
        (10, 5, Subtraction, 5),
        (10, 5, Multiplication, 50),
        (10, 5, Division, 2),
        (0, 5, Addition, 5),
        (-5, 3, Addition, -2),
        (7.5, 2.5, Division, 3.0)
    ])
    def test_calculation_with_various_operations(self, a, b, operation_class, expected):
        """Test calculation with various operations."""
        operation = operation_class()
        calc = Calculation(a, b, operation)
        result = calc.execute()
        assert result == pytest.approx(expected)
    
    def test_calculation_division_by_zero(self):
        """Test calculation with division by zero."""
        division = Division()
        calc = Calculation(5, 0, division)
        
        with pytest.raises(ZeroDivisionError):
            calc.execute()
    
    def test_calculation_string_representation(self):
        """Test string representation of calculation."""
        addition = Addition()
        calc = Calculation(5, 3, addition)
        
        # Before execution
        assert str(calc) == "5 + 3"
        
        # After execution
        calc.execute()
        assert str(calc) == "5 + 3 = 8"
    
    @pytest.mark.parametrize("operation_class, symbol", [
        (Addition, '+'),
        (Subtraction, '-'),
        (Multiplication, '*'),
        (Division, '/')
    ])
    def test_calculation_operation_symbols(self, operation_class, symbol):
        """Test correct operation symbols in string representation."""
        operation = operation_class()
        calc = Calculation(10, 5, operation)
        assert symbol in str(calc)


class TestCalculationFactory:
    """Test cases for CalculationFactory class."""
    
    @pytest.mark.parametrize("operation_type, expected_class", [
        ('add', Addition),
        ('addition', Addition),
        ('+', Addition),
        ('subtract', Subtraction),
        ('subtraction', Subtraction),
        ('-', Subtraction),
        ('multiply', Multiplication),
        ('multiplication', Multiplication),
        ('*', Multiplication),
        ('divide', Division),
        ('division', Division),
        ('/', Division)
    ])
    def test_create_calculation_valid_operations(self, operation_type, expected_class):
        """Test creating calculations with valid operation types."""
        calc = CalculationFactory.create_calculation(5, 3, operation_type)
        assert isinstance(calc.operation, expected_class)
        assert calc.a == 5
        assert calc.b == 3
    
    @pytest.mark.parametrize("invalid_operation", [
        'invalid',
        'mod',
        '%',
        'power',
        '',
        '  '
    ])
    def test_create_calculation_invalid_operations(self, invalid_operation):
        """Test creating calculations with invalid operation types."""
        with pytest.raises(ValueError, match="Unsupported operation"):
            CalculationFactory.create_calculation(5, 3, invalid_operation)
    
    def test_create_calculation_case_insensitive(self):
        """Test that operation types are case insensitive."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'ADD')
        calc2 = CalculationFactory.create_calculation(5, 3, 'add')
        calc3 = CalculationFactory.create_calculation(5, 3, 'Add')
        
        assert type(calc1.operation) == type(calc2.operation) == type(calc3.operation)
    
    def test_create_calculation_whitespace_handling(self):
        """Test that operation types handle whitespace correctly."""
        calc = CalculationFactory.create_calculation(5, 3, '  add  ')
        assert isinstance(calc.operation, Addition)
    
    def test_get_supported_operations(self):
        """Test getting supported operations."""
        operations = CalculationFactory.get_supported_operations()
        assert isinstance(operations, list)
        assert len(operations) > 0
        assert 'add' in operations
        assert '+' in operations
        assert 'divide' in operations
        assert '/' in operations


class TestCalculationHistory:
    """Test cases for CalculationHistory class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.history = CalculationHistory()
    
    def test_history_initialization(self):
        """Test history initialization."""
        assert len(self.history) == 0
        assert self.history.get_history() == []
        assert self.history.get_last_calculation() is None
    
    def test_add_calculation(self):
        """Test adding calculations to history."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'add')
        calc2 = CalculationFactory.create_calculation(10, 2, 'multiply')
        
        self.history.add_calculation(calc1)
        assert len(self.history) == 1
        
        self.history.add_calculation(calc2)
        assert len(self.history) == 2
    
    def test_get_history(self):
        """Test getting calculation history."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'add')
        calc2 = CalculationFactory.create_calculation(10, 2, 'multiply')
        
        self.history.add_calculation(calc1)
        self.history.add_calculation(calc2)
        
        history = self.history.get_history()
        assert len(history) == 2
        assert history[0] == calc1
        assert history[1] == calc2
        
        # Test that returned history is a copy
        history.append("fake_calc")
        assert len(self.history.get_history()) == 2
    
    def test_get_last_calculation(self):
        """Test getting the last calculation."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'add')
        calc2 = CalculationFactory.create_calculation(10, 2, 'multiply')
        
        assert self.history.get_last_calculation() is None
        
        self.history.add_calculation(calc1)
        assert self.history.get_last_calculation() == calc1
        
        self.history.add_calculation(calc2)
        assert self.history.get_last_calculation() == calc2
    
    def test_clear_history(self):
        """Test clearing calculation history."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'add')
        calc2 = CalculationFactory.create_calculation(10, 2, 'multiply')
        
        self.history.add_calculation(calc1)
        self.history.add_calculation(calc2)
        assert len(self.history) == 2
        
        self.history.clear_history()
        assert len(self.history) == 0
        assert self.history.get_history() == []
        assert self.history.get_last_calculation() is None
    
    def test_history_string_representation_empty(self):
        """Test string representation of empty history."""
        result = str(self.history)
        assert "No calculations in history" in result
    
    def test_history_string_representation_with_calculations(self):
        """Test string representation with calculations."""
        calc1 = CalculationFactory.create_calculation(5, 3, 'add')
        calc2 = CalculationFactory.create_calculation(10, 2, 'multiply')
        
        calc1.execute()  # Execute to get result in string
        calc2.execute()
        
        self.history.add_calculation(calc1)
        self.history.add_calculation(calc2)
        
        result = str(self.history)
        assert "Calculation History:" in result
        assert "5 + 3 = 8" in result
        assert "10 * 2 = 20" in result
    
    @pytest.mark.parametrize("num_calculations", [1, 5, 10, 50])
    def test_history_with_multiple_calculations(self, num_calculations):
        """Test history with various numbers of calculations."""
        for i in range(num_calculations):
            calc = CalculationFactory.create_calculation(i, 1, 'add')
            self.history.add_calculation(calc)
        
        assert len(self.history) == num_calculations
        assert len(self.history.get_history()) == num_calculations