# Basic Calculator Program

print("=== Basic Calculator ===")
print("Available operations: +, -, *, /")
print()

# Get user input
try:
    # Input first number
    num1 = float(input("Enter the first number: "))
    
    # Input second number
    num2 = float(input("Enter the second number: "))
    
    # Input operation
    operation = input("Enter the operation (+, -, *, /): ").strip()
    
    # Perform calculation based on operation
    if operation == '+':
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    
    elif operation == '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    
    elif operation == '*':
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    
    elif operation == '/':
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Division by zero is not allowed!")
    
    else:
        print(f"Error: '{operation}' is not a valid operation!")
        print("Please use +, -, *, or /")

except ValueError:
    print("Error: Please enter valid numbers!")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

print("\nThank you for using the calculator!")