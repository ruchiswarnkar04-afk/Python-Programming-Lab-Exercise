# Program to remove duplicates from a list while preserving order

# Original list
numbers = [10, 20, 10, 30, 20, 40, 30]

# Empty list to store unique elements
unique_list = []

# Loop through original list
for num in numbers:
    if num not in unique_list:  # Check if already exists
        unique_list.append(num)

# Display results
print("Original List:", numbers)
print("List after removing duplicates:", unique_list)