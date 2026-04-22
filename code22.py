
# Module: code22.py
# Contains functions for factorial and prime checking

# Function to calculate factorial
def factorial(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Function to check prime number
def is_prime(n):
    if n <= 1:
        return False
    
    for i in range(2, n):
        if n % i == 0:
            return False
    return True