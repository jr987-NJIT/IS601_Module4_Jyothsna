"""
Unit tests for the calculator REPL interface.

This module contains comprehensive tests for the calculator application.
"""

import pytest
from unittest.mock import patch, MagicMock
from io import StringIO
from app.calculator.calculator import Calculator
from app.calculation.calculation import CalculationHistory


class TestCalculator:
    """Test cases for Calculator class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calculator = Calculator()
    
    def test_calculator_initialization(self):
        """Test calculator initialization."""
        assert isinstance(self.calculator.history, CalculationHistory)
        assert self.calculator.running is True
        assert len(self.calculator.history) == 0
    
    @patch('builtins.input', return_value='exit')
    @patch('builtins.print')
    def test_exit_command(self, mock_print, mock_input):
        """Test exit command."""
        self.calculator.start()
        assert self.calculator.running is False
    
    @patch('builtins.input', return_value='quit')
    @patch('builtins.print')
    def test_quit_command(self, mock_print, mock_input):
        """Test quit command."""
        self.calculator.start()
        assert self.calculator.running is False
    
    @patch('builtins.input', return_value='q')
    @patch('builtins.print')
    def test_q_command(self, mock_print, mock_input):
        """Test q command."""
        self.calculator.start()
        assert self.calculator.running is False
    
    @patch('builtins.input', return_value='help')
    @patch('builtins.print')
    def test_help_command(self, mock_print, mock_input):
        """Test help command."""
        self.calculator._process_input('help')
        mock_print.assert_called()
        # Check that help text was printed
        help_calls = [call for call in mock_print.call_args_list if 'Calculator Help' in str(call)]
        assert len(help_calls) > 0
    
    @patch('builtins.input', return_value='h')
    @patch('builtins.print')
    def test_h_command(self, mock_print, mock_input):
        """Test h command."""
        self.calculator._process_input('h')
        mock_print.assert_called()
    
    @patch('builtins.input', return_value='?')
    @patch('builtins.print')
    def test_question_command(self, mock_print, mock_input):
        """Test ? command."""
        self.calculator._process_input('?')
        mock_print.assert_called()
    
    @patch('builtins.print')
    def test_history_command_empty(self, mock_print):
        """Test history command with empty history."""
        self.calculator._process_input('history')
        mock_print.assert_called_with("No calculations in history.")
    
    @patch('builtins.print')
    def test_clear_command(self, mock_print):
        """Test clear history command."""
        # Add a calculation first
        self.calculator._evaluate_expression('5 + 3')
        assert len(self.calculator.history) == 1
        
        self.calculator._process_input('clear')
        assert len(self.calculator.history) == 0
        mock_print.assert_called_with("Calculation history cleared.")
    
    def test_is_expression_format_valid(self):
        """Test expression format validation for valid expressions."""
        assert self.calculator._is_expression_format('5 + 3') is True
        assert self.calculator._is_expression_format('10 - 2') is True
        assert self.calculator._is_expression_format('6 * 4') is True
        assert self.calculator._is_expression_format('15 / 3') is True
    
    def test_is_expression_format_invalid(self):
        """Test expression format validation for invalid expressions."""
        assert self.calculator._is_expression_format('5+3') is False
        assert self.calculator._is_expression_format('5 + 3 + 1') is False
        assert self.calculator._is_expression_format('5 plus 3') is False
        assert self.calculator._is_expression_format('hello') is False
        assert self.calculator._is_expression_format('') is False
    
    @pytest.mark.parametrize("expression, expected", [
        ('5 + 3', 8),
        ('10 - 2', 8),
        ('6 * 4', 24),
        ('15 / 3', 5),
        ('0 + 5', 5),
        ('10 - 10', 0),
        ('7 * 0', 0),
        ('-5 + 3', -2),
        ('2.5 * 4', 10.0)
    ])
    def test_evaluate_expression_valid(self, expression, expected):
        """Test expression evaluation with valid expressions."""
        result = self.calculator._evaluate_expression(expression)
        assert result == pytest.approx(expected)
        assert len(self.calculator.history) >= 1
    
    def test_evaluate_expression_division_by_zero(self):
        """Test expression evaluation with division by zero."""
        with patch('builtins.print') as mock_print:
            result = self.calculator._evaluate_expression('5 / 0')
            assert result is None
            mock_print.assert_called()
    
    def test_evaluate_expression_invalid_format(self):
        """Test expression evaluation with invalid format."""
        with patch('builtins.print') as mock_print:
            result = self.calculator._evaluate_expression('5 + 3 + 1')
            assert result is None
            mock_print.assert_called()
    
    def test_evaluate_expression_invalid_numbers(self):
        """Test expression evaluation with invalid numbers."""
        with patch('builtins.print') as mock_print:
            result = self.calculator._evaluate_expression('abc + 3')
            assert result is None
            mock_print.assert_called()
    
    def test_get_number_valid(self):
        """Test getting valid number from input."""
        with patch('builtins.input', return_value='42'):
            result = self.calculator._get_number("Enter number: ")
            assert result == 42.0
    
    def test_get_number_float(self):
        """Test getting valid float from input."""
        with patch('builtins.input', return_value='3.14'):
            result = self.calculator._get_number("Enter number: ")
            assert result == pytest.approx(3.14)
    
    def test_get_number_negative(self):
        """Test getting valid negative number from input."""
        with patch('builtins.input', return_value='-42'):
            result = self.calculator._get_number("Enter number: ")
            assert result == -42.0
    
    def test_get_number_empty_input(self):
        """Test getting number with empty input then valid input."""
        with patch('builtins.input') as mock_input:
            # Set up side_effect to return empty string first, then valid number
            mock_input.side_effect = ['', '42']
            with patch('builtins.print') as mock_print:
                result = self.calculator._get_number("Enter number: ")
                assert result == 42.0
                # Verify input was called twice
                assert mock_input.call_count == 2
                # Verify error message was printed
                mock_print.assert_called_with("Please enter a valid number.")
    
    def test_get_number_invalid_then_valid(self):
        """Test getting number with invalid input then valid input."""
        with patch('builtins.input') as mock_input:
            # Set up side_effect to return invalid string first, then valid number
            mock_input.side_effect = ['abc', '42']
            with patch('builtins.print') as mock_print:
                result = self.calculator._get_number("Enter number: ")
                assert result == 42.0
                # Verify input was called twice
                assert mock_input.call_count == 2
                # Verify error message was printed
                mock_print.assert_called_with("Please enter a valid number.")

    def test_get_number_empty_input_raises_error(self):
        """Test getting number with persistent empty input raises ValueError."""
        with patch('builtins.input', return_value=''):
            with pytest.raises(ValueError, match="Number cannot be empty"):
                self.calculator._get_number("Enter number: ")

    @patch('builtins.input', side_effect=['+'])
    @patch('builtins.print')
    def test_interactive_calculation_error_getting_numbers(self, mock_print, mock_input):
        """Test interactive calculation when _get_number raises ValueError."""
        # Mock _get_number to raise ValueError
        with patch.object(self.calculator, '_get_number', side_effect=ValueError("Test error")):
            self.calculator._interactive_calculation()
            # Should handle the error and return early
            assert len(self.calculator.history) == 0
            mock_print.assert_called()
    
    @patch('builtins.input', side_effect=['+', '5', '3'])
    @patch('builtins.print')
    def test_interactive_calculation_addition(self, mock_print, mock_input):
        """Test interactive calculation with addition."""
        self.calculator._interactive_calculation()
        assert len(self.calculator.history) == 1
        last_calc = self.calculator.history.get_last_calculation()
        assert last_calc.execute() == 8

    @patch('builtins.input', side_effect=['+', '5', '3'])
    @patch('builtins.print')
    def test_interactive_calculation_valid_inputs(self, mock_print, mock_input):
        """Test interactive calculation with valid inputs."""
        self.calculator._interactive_calculation()
        # Should succeed with valid inputs
        assert len(self.calculator.history) == 1
        last_calc = self.calculator.history.get_last_calculation()
        assert last_calc.execute() == 8
        
    @patch('builtins.input', side_effect=['/', '10', '2'])
    @patch('builtins.print')  
    def test_interactive_calculation_division_valid(self, mock_print, mock_input):
        """Test interactive calculation with valid division."""
        self.calculator._interactive_calculation()
        assert len(self.calculator.history) == 1
        last_calc = self.calculator.history.get_last_calculation()
        assert last_calc.execute() == 5.0
        
    @patch('builtins.input', side_effect=['*', '3', '4'])
    @patch('builtins.print')
    def test_interactive_calculation_multiplication(self, mock_print, mock_input):
        """Test interactive calculation with multiplication."""
        self.calculator._interactive_calculation()
        assert len(self.calculator.history) == 1
        last_calc = self.calculator.history.get_last_calculation()
        assert last_calc.execute() == 12

    @patch('builtins.input', side_effect=['-', '10', '3'])
    @patch('builtins.print')
    def test_interactive_calculation_subtraction(self, mock_print, mock_input):
        """Test interactive calculation with subtraction."""
        self.calculator._interactive_calculation()
        assert len(self.calculator.history) == 1
        last_calc = self.calculator.history.get_last_calculation()
        assert last_calc.execute() == 7
    
    @patch('builtins.input', side_effect=['/', '10', '0'])
    @patch('builtins.print')
    def test_interactive_calculation_division_by_zero(self, mock_print, mock_input):
        """Test interactive calculation with division by zero."""
        self.calculator._interactive_calculation()
        # Should handle the error gracefully
        mock_print.assert_called()
        error_calls = [call for call in mock_print.call_args_list if 'Math Error' in str(call)]
        assert len(error_calls) > 0
    
    @patch('builtins.input', side_effect=['invalid_op', '5', '3'])
    @patch('builtins.print')
    def test_interactive_calculation_invalid_operation(self, mock_print, mock_input):
        """Test interactive calculation with invalid operation."""
        self.calculator._interactive_calculation()
        mock_print.assert_called()
        error_calls = [call for call in mock_print.call_args_list if 'Error' in str(call)]
        assert len(error_calls) > 0
    
    @patch('builtins.input', side_effect=[''])
    @patch('builtins.print')
    def test_interactive_calculation_empty_operation(self, mock_print, mock_input):
        """Test interactive calculation with empty operation."""
        self.calculator._interactive_calculation()
        mock_print.assert_called_with("Operation cannot be empty.")
    
    @patch('builtins.print')
    def test_handle_history_with_calculations(self, mock_print):
        """Test history display with calculations."""
        # Add some calculations
        self.calculator._evaluate_expression('5 + 3')
        self.calculator._evaluate_expression('10 * 2')
        
        self.calculator._handle_history()
        mock_print.assert_called()
        # Check that history was printed
        history_calls = [call for call in mock_print.call_args_list if 'Calculation History' in str(call)]
        assert len(history_calls) > 0
    
    def test_process_input_empty_string(self):
        """Test processing empty input."""
        # Should not raise any errors
        self.calculator._process_input('')
        self.calculator._process_input('   ')
    
    @patch('builtins.print')
    def test_process_input_expression(self, mock_print):
        """Test processing expression input."""
        self.calculator._process_input('5 + 3')
        assert len(self.calculator.history) == 1
        mock_print.assert_called()
        result_calls = [call for call in mock_print.call_args_list if 'Result: 8' in str(call)]
        assert len(result_calls) > 0
    
    @patch('builtins.print')
    def test_handle_calculation_with_generic_exception(self, mock_print):
        """Test calculation handling with generic exception."""
        # Create a mock that raises an unexpected exception
        with patch.object(self.calculator, '_is_expression_format', side_effect=RuntimeError("Unexpected error")):
            self.calculator._handle_calculation('5 + 3')
            mock_print.assert_called()
            error_calls = [call for call in mock_print.call_args_list if 'Error' in str(call)]
            assert len(error_calls) > 0


    @patch('builtins.print')
    def test_handle_calculation_with_generic_exception(self, mock_print):
        """Test calculation handling with generic exception."""
        # Create a mock that raises an unexpected exception
        with patch.object(self.calculator, '_is_expression_format', side_effect=RuntimeError("Unexpected error")):
            self.calculator._handle_calculation('5 + 3')
            mock_print.assert_called()
            error_calls = [call for call in mock_print.call_args_list if 'Error' in str(call)]
            assert len(error_calls) > 0

    @patch('builtins.input', side_effect=['+', '5', '3'])
    @patch('builtins.print')
    def test_process_input_interactive(self, mock_print, mock_input):
        """Test processing input that triggers interactive mode."""
        self.calculator._process_input('calculate')
        assert len(self.calculator.history) == 1


class TestCalculatorEdgeCases:
    """Test edge cases and error conditions."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calculator = Calculator()
    
    @patch('builtins.input', side_effect=KeyboardInterrupt)
    @patch('builtins.print')
    def test_keyboard_interrupt(self, mock_print, mock_input):
        """Test handling keyboard interrupt."""
        self.calculator.start()
        # Should exit gracefully
        assert self.calculator.running is True  # start() method sets it but then exits
    
    @patch('builtins.input', side_effect=EOFError)
    @patch('builtins.print')
    def test_eof_error(self, mock_print, mock_input):
        """Test handling EOF error."""
        self.calculator.start()
        # Should exit gracefully
        assert self.calculator.running is True


class TestCalculatorIntegration:
    """Integration tests for calculator functionality."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.calculator = Calculator()
    
    def test_multiple_calculations_history(self):
        """Test multiple calculations are stored in history correctly."""
        expressions = ['5 + 3', '10 - 2', '6 * 4', '15 / 3']
        expected_results = [8, 8, 24, 5]
        
        for expression, expected in zip(expressions, expected_results):
            result = self.calculator._evaluate_expression(expression)
            assert result == expected
        
        assert len(self.calculator.history) == 4
        
        history = self.calculator.history.get_history()
        for i, (expression, expected) in enumerate(zip(expressions, expected_results)):
            calc = history[i]
            assert calc.execute() == expected
    
    def test_calculation_history_persistence(self):
        """Test that calculation history persists across operations."""
        # Perform several operations
        self.calculator._evaluate_expression('5 + 3')
        self.calculator._evaluate_expression('10 / 2')
        
        # Check history
        assert len(self.calculator.history) == 2
        
        # Perform more operations
        self.calculator._evaluate_expression('7 * 6')
        
        # History should now have 3 items
        assert len(self.calculator.history) == 3
        
        # Check all calculations are present
        history = self.calculator.history.get_history()
        assert history[0].execute() == 8  # 5 + 3
        assert history[1].execute() == 5  # 10 / 2
        assert history[2].execute() == 42  # 7 * 6