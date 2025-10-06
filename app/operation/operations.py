"""
Basic arithmetic operations for the calculator application.

This module provides the core arithmetic operations with proper error handling.
"""

from abc import ABC, abstractmethod
from typing import Union


class Operation(ABC):
    """Abstract base class for arithmetic operations."""
    
    @abstractmethod
    def execute(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Execute the arithmetic operation.
        
        Args:
            a: First operand
            b: Second operand
            
        Returns:
            Result of the operation
            
        Raises:
            ArithmeticError: If operation cannot be performed
        """
        pass  # pragma: no cover


class Addition(Operation):
    """Addition operation class."""
    
    def execute(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Perform addition of two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            Sum of a and b
        """
        return a + b


class Subtraction(Operation):
    """Subtraction operation class."""
    
    def execute(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Perform subtraction of two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            Difference of a and b
        """
        return a - b


class Multiplication(Operation):
    """Multiplication operation class."""
    
    def execute(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Perform multiplication of two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            Product of a and b
        """
        return a * b


class Division(Operation):
    """Division operation class with zero-division error handling."""
    
    def execute(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """
        Perform division of two numbers.
        
        Args:
            a: Dividend
            b: Divisor
            
        Returns:
            Quotient of a divided by b
            
        Raises:
            ZeroDivisionError: If divisor is zero
        """
        # LBYL (Look Before You Leap) approach
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b