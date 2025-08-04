"""
Basic Calculator - A simple command-line calculator
Description: This program provides basic arithmetic operations through a user-friendly CLI interface.
"""

def add(a, b):
    # Performs addition of two numbers.
    return a + b

def subtract(a, b):
    # Performs subtraction of two numbers.
    return a - b

def multiply(a, b):
    # Performs multiplication of two numbers.
    return a * b

def divide(a, b):
    # Performs division of two numbers with zero-division protection.
    # Check for division by zero to prevent runtime error
    if b == 0:
        return "Error! Division by zero."
    return a / b

def calculator():
    """
    Main calculator function that handles the user interface and program flow.
    
    This function provides a continuous loop for calculator operations until
    the user chooses to exit. It handles menu display, user input validation,
    operation selection, and result display.
    """
    # Display welcome message
    print("Welcome to the CLI Calculator!")
    
    # Main program loop - continues until user chooses to exit
    while True:
        # Display menu options
        print("\nChoose an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Exit")

        # Get user's menu choice
        choice = input("Enter your choice (1-5): ")

        # Check if user wants to exit
        if choice == '5':
            print("Thank you for using the calculator. Goodbye!")
            break  # Exit the main loop

        # Validate menu choice - only accept valid options
        if choice not in ['1', '2', '3', '4']:
            print("Invalid choice. Please try again.")
            continue  # Skip to next iteration of loop

        # Get numbers from user with input validation
        try:
            # Attempt to convert input to float (handles both int and float inputs)
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))
        except ValueError:
            # Handle case where user enters non-numeric input
            print("Invalid input. Please enter numbers only.")
            continue  # Skip to next iteration of loop

        # Perform the selected operation based on user's choice
        if choice == '1':
            result = add(num1, num2)
        elif choice == '2':
            result = subtract(num1, num2)
        elif choice == '3':
            result = multiply(num1, num2)
        elif choice == '4':
            result = divide(num1, num2)

        # Display the result
        print(f"Result: {result}")

# Program entry point - start the calculator when script is run
calculator()
