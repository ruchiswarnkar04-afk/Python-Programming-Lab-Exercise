# Program to demonstrate the use of iterators

# Create a list
numbers = [10, 20, 30, 40]

# Create an iterator object using iter()
iterator = iter(numbers)

print("Using iterator to access elements:")

# Access elements using next()
print(next(iterator))  # First element
print(next(iterator))  # Second element
print(next(iterator))  # Third element
print(next(iterator))  # Fourth element

# Uncommenting the next line will raise StopIteration error
# print(next(iterator))