# Program to illustrate mutable and immutable objects

print("---- IMMUTABLE OBJECT EXAMPLE ----")

# Integer (immutable)
a = 10
print("Original value:", a)
print("Original Memory Location:", id(a))

# Modify value
a = a + 5
print("Modified value:", a)
print("New Memory Location:", id(a))

print("\n---- MUTABLE OBJECT EXAMPLE ----")

# List (mutable)
b = [1, 2, 3]
print("Original list:", b)
print("Original Memory Location:", id(b))

# Modify list
b.append(4)
print("Modified list:", b)
print("Memory Location after modification:", id(b))