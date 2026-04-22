# Program to demonstrate list operations

# Initial list
my_list = [10, 20, 30]
print("Initial List:", my_list)


# Append (adds element at end)
my_list.append(40)
print("\nAfter append(40):", my_list)


# Insert (adds element at specific position)

my_list.insert(1, 15)
print("After insert(1, 15):", my_list)


# Extend (adds multiple elements)

my_list.extend([50, 60])
print("After extend([50, 60]):", my_list)


# Remove (removes specific element)
my_list.remove(30)
print("After remove(30):", my_list)

# Pop (removes element by index)
my_list.pop(2)
print("After pop(2):", my_list)

# Sort (arranges in ascending order)
my_list.sort()
print("After sort():", my_list)


# Reverse (reverses the list)
my_list.reverse()
print("After reverse():", my_list)