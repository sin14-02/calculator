<!-- # Basic Calculator

A simple and user-friendly command-line calculator written in Python that performs basic arithmetic operations.

## Table of Contents
- [Features](#features)
- [Installation](#installation)
- [Usage](#usage)
- [Examples](#examples)
- [Error Handling](#error-handling)
- [Code Structure](#code-structure)
- [Contributing](#contributing)

## Features

Addition: Add two numbers together
Subtraction: Subtract one number from another
Multiplication: Multiply two numbers
Division: Divide numbers with zero-division protection
Continuous Operation: Keep calculating until you choose to exit
Input Validation: Handles invalid inputs gracefully
Error Handling: Comprehensive error management
User-Friendly Interface: Clear menu-driven interface

## Installation

1. **Prerequisites**: Python 3.x or higher
2. **Download** the `Basic_calculator.py` file

```bash
# Verify Python installation
python --version
```

## Usage

Run the calculator by executing:

```bash
python Basic_calculator.py
```

### How to Use

1. **Start the Program**: Run the Python script
2. **Choose Operation**: Select from the menu (1-5):
   - `1` for Addition (+)
   - `2` for Subtraction (-)
   - `3` for Multiplication (*)
   - `4` for Division (/)
   - `5` to Exit
3. **Enter Numbers**: Input your first and second numbers
4. **View Result**: The calculation result is displayed
5. **Continue or Exit**: Choose another operation or exit

## Examples

### Sample Session
```
Welcome to the CLI Calculator!

Choose an operation:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
Enter your choice (1-5): 1
Enter first number: 15
Enter second number: 25
Result: 40.0

Choose an operation:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
Enter your choice (1-5): 4
Enter first number: 20
Enter second number: 4
Result: 5.0

Choose an operation:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
Enter your choice (1-5): 4
Enter first number: 10
Enter second number: 0
Result: Error! Division by zero.

Choose an operation:
1. Addition (+)
2. Subtraction (-)
3. Multiplication (*)
4. Division (/)
5. Exit
Enter your choice (1-5): 5
Thank you for using the calculator. Goodbye!
```

## Error Handling

The calculator includes robust error handling for:

- **Division by Zero**: Returns "Error! Division by zero." instead of crashing
- **Invalid Input**: Prompts user to re-enter valid numbers when non-numeric input is provided
- **Invalid Menu Choices**: Asks user to select valid options (1-5) when invalid choice is entered

## Code Structure

The program consists of the following functions:

### Core Operations
- `add(a, b)`: Performs addition of two numbers
- `subtract(a, b)`: Performs subtraction of two numbers  
- `multiply(a, b)`: Performs multiplication of two numbers
- `divide(a, b)`: Performs division with zero-division protection

### Main Program
- `calculator()`: Main function that handles:
  - User interface and menu display
  - Input validation and error handling
  - Operation selection and execution
  - Program flow control

## Key Features

### Input Validation
- Accepts both integers and floating-point numbers
- Handles invalid input gracefully with try-catch blocks
- Provides clear error messages for user guidance

### User Experience
- Clean, intuitive menu system
- Continuous operation until user chooses to exit
- Clear result display
- Friendly welcome and goodbye messages

### Reliability
- Comprehensive error handling
- Zero-division protection
- Input type validation
- Menu choice validation -->
