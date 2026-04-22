# Program to demonstrate tuple packing and unpacking with nested tuples

# Tuple Packing
# Packing values into a tuple
student = ("John", 21, ("Math", 85), ("Science", 90))

print("Packed Tuple:", student)
# Tuple Unpacking
# Unpacking the main tuple
name, age, subject1, subject2 = student

print("\nAfter Unpacking:")
print("Name:", name)
print("Age:", age)

# Unpacking nested tuples
sub1_name, sub1_marks = subject1
sub2_name, sub2_marks = subject2

print("Subject 1:", sub1_name, "-", sub1_marks)
print("Subject 2:", sub2_name, "-", sub2_marks)