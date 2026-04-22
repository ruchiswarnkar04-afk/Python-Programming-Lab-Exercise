# Program to read a file and count lines, words, and characters

# Open the file in read mode
file =open("sample.txt", "r")

# Initialize counters
lines = 0
words = 0
characters = 0

# Read file line by line
for line in file:
    lines += 1
    words += len(line.split())      # Count words in line
    characters += len(line)         # Count characters in line

# Close the file
file.close()

# Display results
print("Number of lines:", lines)
print("Number of words:", words)
print("Number of characters:", characters)