# Program to validate email and phone number using regular expressions

import re

# Take input from user
email = input("Enter email: ")
phone = input("Enter phone number: ")

# Regular expression patterns
email_pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
phone_pattern = r'^\d{10}$'   # 10-digit phone number

# Validate email
if re.match(email_pattern, email):
    print("Valid Email")
else:
    print("Invalid Email")

# Validate phone number
if re.match(phone_pattern, phone):
    print("Valid Phone Number")
else:
    print("Invalid Phone Number")