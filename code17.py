# Program to copy contents of one file to another after removing digits

# Open source file in read mode
with open ("source.txt", "r") as src:
    content = src.read()

# Remove digits from content
new_content = ""
for char in content:
    if not char.isdigit():   # Check if character is not a digit
        new_content += char

# Open destination file in write mode
with open("destination.txt", "w") as dest:
    dest.write(new_content)

print("File copied successfully after removing digits.")