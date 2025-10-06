# Professional Calculator Application

[![Python Calculator Application CI](https://github.com/jr987-NJIT/IS601_Module4_Jyothsna/actions/workflows/python-app.yml/badge.svg)](https://github.com/jr987-NJIT/IS601_Module4_Jyothsna/actions/workflows/python-app.yml)
[![codecov](https://codecov.io/gh/jr987-NJIT/IS601_Module4_Jyothsna/branch/main/graph/badge.svg)](https://codecov.io/gh/jr987-NJIT/IS601_Module4_Jyothsna)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)

A modular, professional-grade command-line calculator application implemented in Python with comprehensive error handling, testing, and continuous integration.

## 🌟 Features

- **REPL Interface**: Interactive Read-Eval-Print Loop for continuous user interaction
- **Arithmetic Operations**: Addition, subtraction, multiplication, and division
- **Multiple Input Modes**: 
  - Expression format: `5 + 3`, `10 - 2`, etc.
  - Interactive mode with prompts
- **Calculation History**: Maintain and display session calculation history
- **Comprehensive Error Handling**: 
  - LBYL (Look Before You Leap) paradigm implementation
  - EAFP (Easier to Ask Forgiveness than Permission) paradigm implementation
  - Graceful handling of division by zero and invalid inputs
- **Special Commands**: help, history, clear, exit
- **Professional Code Quality**: 
  - 100% test coverage
  - Modular design following DRY principles
  - Type hints and comprehensive documentation

## 📁 Project Structure

```
module4/
├── app/
│   ├── __init__.py
│   ├── calculator/
│   │   ├── __init__.py
│   │   └── calculator.py          # Main calculator REPL interface
│   ├── calculation/
│   │   ├── __init__.py
│   │   └── calculation.py         # Calculation management classes
│   └── operation/
│       ├── __init__.py
│       └── operations.py          # Arithmetic operation classes
├── tests/
│   ├── conftest.py               # Test configuration and fixtures
│   ├── test_calculator.py       # Calculator interface tests
│   ├── test_calculations.py     # Calculation management tests
│   └── test_operations.py       # Operation tests
├── .github/
│   └── workflows/
│       └── python-app.yml       # GitHub Actions CI/CD pipeline
├── main.py                      # Application entry point
├── requirements.txt             # Python dependencies
├── pytest.ini                  # Pytest configuration
├── .gitignore                  # Git ignore rules
└── README.md                   # This file
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/jr987-NJIT/IS601_Module4_Jyothsna.git
   cd IS601_Module4_Jyothsna
   ```

2. **Create and activate a virtual environment:**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   
   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

### Running the Calculator

```bash
python main.py
```

## 💻 Usage Examples

### Expression Mode
```
calculator> 5 + 3
Result: 8.0

calculator> 15 / 3
Result: 5.0

calculator> 10.5 * 2
Result: 21.0
```

### Interactive Mode
```
calculator> [Press Enter]

Available operations: +, -, *, / (or add, subtract, multiply, divide)
Enter operation: +
Enter first number: 25
Enter second number: 17
Result: 25.0 + 17.0 = 42.0
```

### Special Commands
```
calculator> help
# Displays comprehensive help information

calculator> history
Calculation History:
  1. 5.0 + 3.0 = 8.0
  2. 15.0 / 3.0 = 5.0
  3. 25.0 + 17.0 = 42.0

calculator> clear
Calculation history cleared.

calculator> exit
Thank you for using the calculator!
```

## 🧪 Testing

The project maintains 100% test coverage with comprehensive unit and integration tests.

### Run Tests
```bash
# Run all tests with coverage
pytest

# Run tests with detailed coverage report
pytest --cov=app --cov-report=html

# Run specific test file
pytest tests/test_operations.py
```

### Test Categories

- **Unit Tests**: Test individual components (operations, calculations, calculator)
- **Parameterized Tests**: Test multiple scenarios efficiently
- **Integration Tests**: Test component interactions
- **Error Handling Tests**: Verify proper error management

## 🏗️ Architecture

### Design Patterns

- **Factory Pattern**: `CalculationFactory` creates calculation instances
- **Strategy Pattern**: Different operation classes implement common interface
- **Command Pattern**: Calculator processes user commands

### Error Handling Paradigms

#### LBYL (Look Before You Leap)
```python
# Check condition before proceeding
if b == 0:
    raise ZeroDivisionError("Cannot divide by zero")
return a / b
```

#### EAFP (Easier to Ask Forgiveness than Permission)
```python
# Try operation and handle exceptions
try:
    return float(user_input)
except ValueError:
    raise ValueError("Invalid number format")
```

### Key Classes

- **`Operation`**: Abstract base class for arithmetic operations
- **`Calculation`**: Represents a single calculation with operands and result
- **`CalculationFactory`**: Creates calculations based on operation type
- **`CalculationHistory`**: Manages calculation session history
- **`Calculator`**: Main REPL interface and user interaction handler

## 🔧 Development

### Code Quality Tools

The project uses several tools to maintain code quality:

- **pytest**: Testing framework with coverage reporting
- **black**: Code formatting (optional in CI)
- **isort**: Import sorting (optional in CI)
- **flake8**: Linting and style checking
- **mypy**: Static type checking
- **bandit**: Security vulnerability scanning

### Pre-commit Setup (Optional)

```bash
pip install pre-commit
pre-commit install
```

## 🚀 Continuous Integration

The project uses GitHub Actions for automated testing and quality assurance:

- **Multi-Python Version Testing**: Tests on Python 3.8, 3.9, and 3.11
- **Coverage Enforcement**: Fails if coverage drops below 100%
- **Code Quality Checks**: Linting, formatting, and security scanning
- **Automated Dependency Updates**: Security and compatibility monitoring

### Workflow Features

- Automatic test execution on push/PR
- Coverage reporting with Codecov integration
- Code quality analysis
- Security vulnerability scanning
- Matrix testing across Python versions

## 📋 Assignment Requirements Met

✅ **Repository Setup**: Git repository with proper structure  
✅ **Application Development**: Professional calculator with REPL interface  
✅ **Arithmetic Operations**: Addition, subtraction, multiplication, division  
✅ **User Interface**: Clear prompts and user-friendly interaction  
✅ **Input Validation**: Comprehensive validation with error handling  
✅ **Error Handling**: Both LBYL and EAFP paradigms implemented  
✅ **Calculation Management**: Factory pattern and history management  
✅ **Special Commands**: help, history, exit functionality  
✅ **Best Practices**: DRY principle and modular design  
✅ **Unit Testing**: Comprehensive pytest test suite  
✅ **Parameterized Tests**: Multiple scenario testing  
✅ **100% Test Coverage**: Full code coverage with pragma comments  
✅ **Documentation**: Comprehensive README and code documentation  
✅ **GitHub Actions**: Automated CI/CD with coverage enforcement  

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

### Development Guidelines

- Maintain 100% test coverage
- Follow existing code style and patterns
- Add type hints for new functions
- Update documentation for new features
- Ensure all CI checks pass

## 📝 License

This project is developed for educational purposes as part of the IS601 course at NJIT.

## 📞 Support

For questions or issues, please:

1. Check existing [GitHub Issues](https://github.com/jr987-NJIT/IS601_Module4_Jyothsna/issues)
2. Create a new issue with detailed description
3. Contact the development team

## 🏆 Acknowledgments

- Course: IS601 - Web Systems Development
- Institution: New Jersey Institute of Technology (NJIT)
- Assignment: Module 4 - Professional Calculator Application

---

**Note**: This calculator application demonstrates professional software development practices including modular architecture, comprehensive testing, error handling, and continuous integration. It serves as an example of production-ready Python application development.