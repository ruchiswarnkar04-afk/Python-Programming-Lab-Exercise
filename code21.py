# Program to compare recursive and iterative Fibonacci with execution time

import time
# Recursive Fibonacci
def fib_recursive(n):
    if n <= 1:
        return n
    return fib_recursive(n-1) + fib_recursive(n-2)

# Iterative Fibonacci
def fib_iterative(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


# Input
n = int(input("Enter a number: "))


# Recursive Execution Time
start = time.time()
rec_result = fib_recursive(n)
end = time.time()
rec_time = end - start

# Iterative Execution Time
start = time.time()
iter_result = fib_iterative(n)
end = time.time()
iter_time = end - start

# Output
print("\nFibonacci (Recursive):", rec_result)
print("Time taken (Recursive):", rec_time)

print("\nFibonacci (Iterative):", iter_result)
print("Time taken (Iterative):", iter_time)