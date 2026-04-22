# Program to illustrate class variables and instance variables

class Student:
    
    # Class variable (common for all students)
    school = "ABC School"
    
    # Constructor
    def __init__(self, name, marks):
        # Instance variables (unique for each object)
        self.name = name
        self.marks = marks

    # Method to display details
    def display(self):
        print("Name:", self.name)
        print("Marks:", self.marks)
        print("School:", Student.school)
        print()

# Create objects
s1 = Student("Alice", 85)
s2 = Student("Bob", 90)

# Display details
s1.display()
s2.display()

# Modify class variable
Student.school = "XYZ School"

print("After changing class variable:\n")

# Display again
s1.display()
s2.display()