# Program to find second largest and second smallest elements in a list
# without using built-in functions like sort()

# Input list
numbers = [10, 5, 20, 8, 15]

# Initialize variables
largest = second_largest = float('-inf')
smallest = second_smallest = float('inf')

# Loop through the list
for num in numbers:
    
    # Find largest and second largest
    if num > largest:
        second_largest = largest
        largest = num
    elif num > second_largest and num != largest:
        second_largest = num

    # Find smallest and second smallest
    if num < smallest:
        second_smallest = smallest
        smallest = num
    elif num < second_smallest and num != smallest:
        second_smallest = num

# Display results
print("List:", numbers)
print("Second Largest:", second_largest)
print("Second Smallest:", second_smallest)