# Program to create a dictionary of student names and marks
# and find topper, average marks, and sort by marks

# Create dictionary
students = {
    "Alice": 85,
    "Bob": 90,
    "Charlie": 78,
    "David": 92,
    "Eve": 88
}

print("Student Marks:", students)

# Find Topper
topper = ""
highest_marks = -1

for name in students:
    if students[name] > highest_marks:
        highest_marks = students[name]
        topper = name

print("\nTopper:", topper, "with marks", highest_marks)


# Find Average Marks
total = 0
count = 0

for marks in students.values():
    total += marks
    count += 1

average = total / count
print("Average Marks:", average)


# Sort Students by Marks
# Convert dictionary to list of tuples
student_list = list(students.items())

# Simple sorting (without built-in sort functions)
for i in range(len(student_list)):
    for j in range(i + 1, len(student_list)):
        if student_list[i][1] > student_list[j][1]:
            # Swap
            student_list[i], student_list[j] = student_list[j], student_list[i]

print("\nStudents sorted by marks (ascending):")
for item in student_list:
    print(item[0], ":", item[1])