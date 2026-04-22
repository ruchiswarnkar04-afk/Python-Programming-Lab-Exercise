# Program to check password strength using regex

import re

# Take input
password = input("Enter password: ")

# Define regex pattern
pattern = r'^(?=.*[a-z])(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=]).{8,}$'

# Validate password
if re.match(pattern, password):
    print("Strong Password")
else:
    print("Weak Password")