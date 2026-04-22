# Program to count frequency of each word in a text using dictionary

# Take input from user
text = input("Enter a sentence: ")

# Convert text to lowercase and split into words
words = text.lower().split()

# Create empty dictionary
word_count = {}

# Count frequency of each word
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

# Display result
print("\nWord Frequency:")
for word, count in word_count.items():
    print(word, ":", count)