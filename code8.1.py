# Program to check palindrome using slicing

# Take input
text = input("Enter a string: ")

# Reverse using slicing
reverse_text = text[::-1]

# Check palindrome
if text == reverse_text:
    print("The string is a palindrome")
else:
    print("The string is not a palindrome")