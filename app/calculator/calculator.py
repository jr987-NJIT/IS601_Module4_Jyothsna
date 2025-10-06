"""
Professional Calculator Application with REPL Interface.

This module provides a command-line calculator with a Read-Eval-Print Loop interface,
comprehensive error handling, and calculation history management.
"""

import sys
from typing import Union, Tuple, Optional
from app.calculation.calculation import CalculationFactory, CalculationHistory, Calculation


class Calculator:
    """
    Professional calculator with REPL interface and comprehensive error handling.
    """
    
    def __init__(self):
        """Initialize the calculator with empty history."""
        self.history = CalculationHistory()
        self.running = True
    
    def start(self) -> None:
        """
        Start the calculator REPL interface.
        """
        self._print_welcome_message()
        
        while self.running:
            try:
                user_input = input("\ncalculator> ").strip()
                
                if not user_input:
                    continue  # pragma: no cover
                    
                self._process_input(user_input)
                
            except KeyboardInterrupt:
                print("\n\nExiting calculator...")
                break
            except EOFError:
                print("\n\nExiting calculator...")
                break
            except Exception as e:  # pragma: no cover
                print(f"Unexpected error: {e}")
                print("Please try again or type 'help' for assistance.")
    
    def _process_input(self, user_input: str) -> None:
        """
        Process user input and execute appropriate action.
        
        Args:
            user_input: User's input string
        """
        # Handle special commands
        if user_input.lower() in ['exit', 'quit', 'q']:
            self._handle_exit()
            return
        
        if user_input.lower() in ['help', 'h', '?']:
            self._handle_help()
            return
        
        if user_input.lower() in ['history', 'hist']:
            self._handle_history()
            return
        
        if user_input.lower() in ['clear', 'cls']:
            self._handle_clear_history()
            return
        
        # Try to parse and execute calculation
        self._handle_calculation(user_input)
    
    def _handle_calculation(self, user_input: str) -> None:
        """
        Handle calculation input with comprehensive error handling.
        
        Args:
            user_input: User's calculation input
        """
        try:
            # Try to parse the input as a mathematical expression
            if self._is_expression_format(user_input):
                result = self._evaluate_expression(user_input)
                if result is not None:
                    print(f"Result: {result}")
                return
            
            # Otherwise, use interactive mode
            self._interactive_calculation()
            
        except Exception as e:
            print(f"Error: {e}")
            print("Please check your input or type 'help' for assistance.")
    
    def _is_expression_format(self, user_input: str) -> bool:
        """
        Check if input is in expression format (e.g., "5 + 3").
        
        Args:
            user_input: User's input string
            
        Returns:
            True if input appears to be an expression
        """
        # LBYL approach - check format before processing
        parts = user_input.split()
        return len(parts) == 3 and parts[1] in ['+', '-', '*', '/']
    
    def _evaluate_expression(self, expression: str) -> Optional[float]:
        """
        Evaluate a mathematical expression.
        
        Args:
            expression: Mathematical expression string
            
        Returns:
            Result of evaluation or None if invalid
        """
        try:
            parts = expression.split()
            if len(parts) != 3:
                raise ValueError("Invalid expression format. Use: number operator number")
            
            # EAFP approach - try to convert and handle exceptions
            try:
                a = float(parts[0])
                operator = parts[1]
                b = float(parts[2])
            except ValueError:
                raise ValueError("Invalid numbers in expression")
            
            calculation = CalculationFactory.create_calculation(a, b, operator)
            result = calculation.execute()
            self.history.add_calculation(calculation)
            
            return result
            
        except Exception as e:
            print(f"Error evaluating expression: {e}")
            return None
    
    def _interactive_calculation(self) -> None:
        """
        Handle interactive calculation input with prompts.
        """
        try:
            # Get operation type
            print("\nAvailable operations: +, -, *, / (or add, subtract, multiply, divide)")
            operation = input("Enter operation: ").strip()
            
            if not operation:
                print("Operation cannot be empty.")
                return
            
            # Get first number with EAFP approach
            try:
                a = self._get_number("Enter first number: ")
                b = self._get_number("Enter second number: ")
            except ValueError as e:
                print(f"Error: {e}")
                return  # pragma: no cover
            
            # Create and execute calculation
            calculation = CalculationFactory.create_calculation(a, b, operation)
            result = calculation.execute()
            
            self.history.add_calculation(calculation)
            print(f"\nResult: {calculation}")
            
        except ValueError as e:
            print(f"Error: {e}")
        except ZeroDivisionError as e:
            print(f"Math Error: {e}")
        except Exception as e:
            print(f"Unexpected error: {e}")
    
    def _get_number(self, prompt: str) -> float:
        """
        Get and validate a number from user input.
        
        Args:
            prompt: Prompt message for user
            
        Returns:
            Valid number
            
        Raises:
            ValueError: If input is not a valid number
        """
        while True:
            try:
                user_input = input(prompt).strip()
                if not user_input:
                    raise ValueError("Number cannot be empty")
                return float(user_input)
            except ValueError:
                print("Please enter a valid number.")
                continue  # pragma: no cover
    
    def _handle_exit(self) -> None:
        """Handle exit command."""
        print("Thank you for using the calculator!")
        self.running = False
    
    def _handle_help(self) -> None:
        """Display help information."""
        help_text = """
Calculator Help:
================

Usage:
  1. Expression format: 5 + 3, 10 - 2, 6 * 4, 15 / 3
  2. Interactive mode: Just press Enter and follow prompts
  
Supported Operations:
  + or add        - Addition
  - or subtract   - Subtraction  
  * or multiply   - Multiplication
  / or divide     - Division

Special Commands:
  help, h, ?      - Show this help message
  history, hist   - Show calculation history
  clear, cls      - Clear calculation history  
  exit, quit, q   - Exit calculator

Examples:
  calculator> 5 + 3
  calculator> 10.5 / 2
  calculator> help
  calculator> history
        """
        print(help_text)
    
    def _handle_history(self) -> None:
        """Display calculation history."""
        if len(self.history) == 0:
            print("No calculations in history.")
        else:
            print(f"\n{self.history}")
    
    def _handle_clear_history(self) -> None:
        """Clear calculation history."""
        self.history.clear_history()
        print("Calculation history cleared.")
    
    def _print_welcome_message(self) -> None:
        """Print welcome message and instructions."""
        welcome_text = """
╔══════════════════════════════════════════╗
║          Professional Calculator         ║
║             Version 1.0.0               ║
╚══════════════════════════════════════════╝

Welcome! You can:
• Enter expressions like: 5 + 3, 10 - 2, 6 * 4, 15 / 3
• Press Enter for interactive mode
• Type 'help' for more information
• Type 'exit' to quit

Let's calculate!
        """
        print(welcome_text)


def main():  # pragma: no cover
    """Main entry point for the calculator application."""
    calculator = Calculator()
    calculator.start()


if __name__ == "__main__":  # pragma: no cover
    main()