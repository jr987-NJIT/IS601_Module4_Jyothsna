"""
Test configuration and fixtures.

This module provides common test configuration and fixtures.
"""

import pytest
import sys
import os

# Add the project root to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


@pytest.fixture
def sample_calculations():
    """Provide sample calculation data for tests."""
    return [
        (5, 3, 'add', 8),
        (10, 2, 'subtract', 8),
        (6, 4, 'multiply', 24),
        (15, 3, 'divide', 5),
        (0, 5, 'add', 5),
        (-5, 3, 'add', -2),
        (7.5, 2.5, 'divide', 3.0)
    ]


@pytest.fixture
def operations_data():
    """Provide operation test data."""
    return {
        'addition': [(5, 3, 8), (0, 0, 0), (-5, 3, -2), (1.5, 2.5, 4.0)],
        'subtraction': [(5, 3, 2), (0, 0, 0), (-5, 3, -8), (1.5, 0.5, 1.0)],
        'multiplication': [(5, 3, 15), (0, 5, 0), (-5, 3, -15), (2.5, 4, 10.0)],
        'division': [(6, 3, 2), (0, 5, 0), (-6, 3, -2), (7.5, 2.5, 3.0)]
    }