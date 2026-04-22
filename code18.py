# Program to accept command-line arguments and perform arithmetic operations

import sys  # Module to access command-line arguments

# Check if sufficient arguments are provided
if len(sys.argv) != 4:
    print("Usage: python program.py <num1> <operator> <num2>")
    sys.exit()

# Get values from command-line
num1 = float(sys.argv[1])
operator = sys.argv[2]
num2 = float(sys.argv[3])

# Perform operation based on operator
if operator == "+":
    result = num1 + num2
elif operator == "-":
    result = num1 - num2
elif operator == "*":
    result = num1 * num2
elif operator == "/":
    if num2 != 0:
        result = num1 / num2
    else:
        print("Error: Division by zero")
        sys.exit()
else:
    print("Invalid operator! Use +, -, *, /")
    sys.exit()

# Display result
print("Result:", result)