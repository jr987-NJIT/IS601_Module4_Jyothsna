"""
Calculation management system for the calculator application.

This module provides classes for representing calculations and creating them.
"""

from typing import Union, List
from app.operation.operations import Operation, Addition, Subtraction, Multiplication, Division


class Calculation:
    """
    Represents a single calculation with operands, operation, and result.
    """
    
    def __init__(self, a: Union[int, float], b: Union[int, float], operation: Operation):
        """
        Initialize a calculation.
        
        Args:
            a: First operand
            b: Second operand
            operation: Operation to perform
        """
        self.a = a
        self.b = b
        self.operation = operation
        self._result = None
    
    def execute(self) -> Union[int, float]:
        """
        Execute the calculation and return the result.
        
        Returns:
            Result of the calculation
            
        Raises:
            ArithmeticError: If calculation cannot be performed
        """
        if self._result is None:
            self._result = self.operation.execute(self.a, self.b)
        return self._result
    
    @property
    def result(self) -> Union[int, float, None]:
        """Get the result of the calculation if it has been executed."""
        return self._result
    
    def __str__(self) -> str:
        """String representation of the calculation."""
        operation_name = self.operation.__class__.__name__.lower()
        if self._result is not None:
            return f"{self.a} {self._get_operation_symbol()} {self.b} = {self._result}"
        return f"{self.a} {self._get_operation_symbol()} {self.b}"
    
    def _get_operation_symbol(self) -> str:
        """Get the mathematical symbol for the operation."""
        operation_symbols = {
            'addition': '+',
            'subtraction': '-',
            'multiplication': '*',
            'division': '/'
        }
        operation_name = self.operation.__class__.__name__.lower()
        return operation_symbols.get(operation_name, '?')


class CalculationFactory:
    """
    Factory class for creating calculations based on operation type.
    """
    
    _operations = {
        'add': Addition,
        'addition': Addition,
        '+': Addition,
        'subtract': Subtraction,
        'subtraction': Subtraction,
        '-': Subtraction,
        'multiply': Multiplication,
        'multiplication': Multiplication,
        '*': Multiplication,
        'divide': Division,
        'division': Division,
        '/': Division
    }
    
    @classmethod
    def create_calculation(cls, a: Union[int, float], b: Union[int, float], 
                          operation_type: str) -> Calculation:
        """
        Create a calculation based on operation type.
        
        Args:
            a: First operand
            b: Second operand
            operation_type: Type of operation to perform
            
        Returns:
            Calculation instance
            
        Raises:
            ValueError: If operation type is not supported
        """
        operation_type = operation_type.lower().strip()
        
        if operation_type not in cls._operations:
            raise ValueError(f"Unsupported operation: {operation_type}")
        
        operation_class = cls._operations[operation_type]
        operation = operation_class()
        return Calculation(a, b, operation)
    
    @classmethod
    def get_supported_operations(cls) -> List[str]:
        """
        Get list of supported operation types.
        
        Returns:
            List of supported operation names
        """
        return list(set(cls._operations.keys()))


class CalculationHistory:
    """
    Manages the history of calculations performed during a session.
    """
    
    def __init__(self):
        """Initialize empty calculation history."""
        self._history: List[Calculation] = []
    
    def add_calculation(self, calculation: Calculation) -> None:
        """
        Add a calculation to the history.
        
        Args:
            calculation: Calculation to add to history
        """
        self._history.append(calculation)
    
    def get_history(self) -> List[Calculation]:
        """
        Get the complete calculation history.
        
        Returns:
            List of all calculations in history
        """
        return self._history.copy()
    
    def get_last_calculation(self) -> Union[Calculation, None]:
        """
        Get the most recent calculation.
        
        Returns:
            Last calculation or None if history is empty
        """
        return self._history[-1] if self._history else None
    
    def clear_history(self) -> None:
        """Clear all calculations from history."""
        self._history.clear()
    
    def __len__(self) -> int:
        """Get the number of calculations in history."""
        return len(self._history)
    
    def __str__(self) -> str:
        """String representation of calculation history."""
        if not self._history:
            return "No calculations in history."
        
        history_str = "Calculation History:\n"
        for i, calc in enumerate(self._history, 1):
            history_str += f"{i:3}. {calc}\n"
        return history_str