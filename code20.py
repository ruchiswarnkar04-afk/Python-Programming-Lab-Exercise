# Program to implement map(), filter(), and reduce() manually

# Manual map() implementation
def my_map(func, iterable):
    result = []
    for item in iterable:
        result.append(func(item))
    return result


# Manual filter() implementation
def my_filter(func, iterable):
    result = []
    for item in iterable:
        if func(item):
            result.append(item)
    return result

# Manual reduce() implementation
def my_reduce(func, iterable):
    iterator = iter(iterable)
    result = next(iterator)  # Initialize with first element

    for item in iterator:
        result = func(result, item)
    return result

# Example functions
def square(x):
    return x * x

def is_even(x):
    return x % 2 == 0

def add(x, y):
    return x + y

# Test data
numbers = [1, 2, 3, 4, 5]

# Using custom functions
print("Original List:", numbers)

print("\nUsing my_map (square):")
print(my_map(square, numbers))

print("\nUsing my_filter (even numbers):")
print(my_filter(is_even, numbers))

print("\nUsing my_reduce (sum of elements):")
print(my_reduce(add, numbers))