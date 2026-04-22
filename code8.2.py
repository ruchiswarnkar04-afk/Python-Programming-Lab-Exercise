# Program to check palindrome without slicing

# Take input
text = input("Enter a string: ")

# Initialize empty string for reverse
reverse_text = ""

# Reverse manually
for char in text:
    reverse_text = char + reverse_text

# Check palindrome
if text == reverse_text:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")