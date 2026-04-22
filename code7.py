# Program to count vowels, consonants, digits, and special characters

# Take input from user
text = input("Enter a string: ")

# Initialize counters
vowels = 0
consonants = 0
digits = 0
special_chars = 0

# Define vowels
vowel_set = "aeiouAEIOU"

# Loop through each character
for char in text:
    if char.isalpha():  # Check if alphabet
        if char in vowel_set:
            vowels += 1
        else:
            consonants += 1
    elif char.isdigit():  # Check if digit
        digits += 1
    else:
        special_chars += 1  # Everything else

# Display results
print("\nEntered String:", text)
print("Vowels:", vowels)
print("Consonants:", consonants)
print("Digits:", digits)
print("Special Characters:", special_chars)