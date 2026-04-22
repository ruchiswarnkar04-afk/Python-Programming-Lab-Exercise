# Program to demonstrate different types of operators in Python

a = 10
b = 5

# Arithmetic Operators

print("---- Arithmetic Operators ----")
print("a + b =", a + b)   # Addition
print("a - b =", a - b)   # Subtraction
print("a * b =", a * b)   # Multiplication
print("a / b =", a / b)   # Division
print("a % b =", a % b)   # Modulus
print("a ** b =", a ** b) # Exponentiation
print("a // b =", a // b) # Floor division

# Relational (Comparison) Operators

print("\n---- Relational Operators ----")
print("a == b:", a == b)  # Equal to
print("a != b:", a != b)  # Not equal to
print("a > b:", a > b)    # Greater than
print("a < b:", a < b)    # Less than
print("a >= b:", a >= b)  # Greater than or equal
print("a <= b:", a <= b)  # Less than or equal


# Logical Operators

print("\n---- Logical Operators ----")
print("a > 0 and b > 0:", a > 0 and b > 0)  # AND
print("a > 0 or b < 0:", a > 0 or b < 0)    # OR
print("not(a > b):", not(a > b))            # NOT


# Bitwise Operators

print("\n---- Bitwise Operators ----")
print("a & b =", a & b)  # AND
print("a | b =", a | b)  # OR
print("a ^ b =", a ^ b)  # XOR
print("~a =", ~a)        # NOT
print("a << 1 =", a << 1) # Left shift
print("a >> 1 =", a >> 1) # Right shift


# Assignment Operators

print("\n---- Assignment Operators ----")
x = 10
print("Initial x =", x)

x += 5
print("x += 5 ->", x)

x -= 3
print("x -= 3 ->", x)

x *= 2
print("x *= 2 ->", x)

x /= 4
print("x /= 4 ->", x)

x %= 3
print("x %= 3 ->", x)

x **= 2
print("x **= 2 ->", x)

x //= 2
print("x //= 2 ->", x)