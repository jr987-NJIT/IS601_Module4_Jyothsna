"""
Example usage of the Professional Calculator Application.

This script demonstrates how to use the calculator programmatically.
"""

from app.calculator.calculator import Calculator
from app.calculation.calculation import CalculationFactory, CalculationHistory
from app.operation.operations import Addition, Subtraction, Multiplication, Division


def demonstration():
    """Demonstrate calculator functionality programmatically."""
    print("=== Professional Calculator Demonstration ===\n")
    
    # Example 1: Using operations directly
    print("1. Direct operation usage:")
    add_op = Addition()
    result = add_op.execute(10, 5)
    print(f"   10 + 5 = {result}")
    
    div_op = Division()
    result = div_op.execute(20, 4)
    print(f"   20 / 4 = {result}")
    
    # Example 2: Using CalculationFactory
    print("\n2. Using CalculationFactory:")
    calc1 = CalculationFactory.create_calculation(15, 3, 'multiply')
    result1 = calc1.execute()
    print(f"   {calc1}")
    
    calc2 = CalculationFactory.create_calculation(25, 7, 'subtract')
    result2 = calc2.execute()
    print(f"   {calc2}")
    
    # Example 3: Using CalculationHistory
    print("\n3. Managing calculation history:")
    history = CalculationHistory()
    
    # Add several calculations
    calculations = [
        CalculationFactory.create_calculation(8, 2, '+'),
        CalculationFactory.create_calculation(12, 3, '/'),
        CalculationFactory.create_calculation(5, 7, '*'),
    ]
    
    for calc in calculations:
        calc.execute()  # Execute the calculation
        history.add_calculation(calc)
    
    print(f"   {history}")
    
    # Example 4: Error handling
    print("\n4. Error handling demonstration:")
    try:
        div_calc = CalculationFactory.create_calculation(10, 0, 'divide')
        result = div_calc.execute()
        print(f"   {div_calc}")
    except ZeroDivisionError as e:
        print(f"   Error caught: {e}")
    
    try:
        invalid_calc = CalculationFactory.create_calculation(5, 3, 'invalid_operation')
    except ValueError as e:
        print(f"   Error caught: {e}")
    
    print(f"\n   Supported operations: {CalculationFactory.get_supported_operations()}")
    
    print("\n=== Demonstration complete! ===")
    print("Run 'python main.py' to start the interactive calculator.")


if __name__ == "__main__":
    demonstration()