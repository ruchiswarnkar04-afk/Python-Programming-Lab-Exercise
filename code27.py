# Program to retrieve and display records from MySQL table

import mysql.connector # type: ignore

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # your username
    password="ruchi@1234",  # your password
    database="testdb"
)

# Create cursor object
cursor = conn.cursor()

# Execute SELECT query
cursor.execute("SELECT * FROM students")

# Fetch all records
records = cursor.fetchall()

# Display records
print("Student Records:\n")
for row in records:
    print("ID:", row[0], "Name:", row[1], "Marks:", row[2])

# Close connection
cursor.close()
conn.close()