# Program to connect to MySQL, create a table, and insert records

import mysql.connector# type: ignore

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # your username
    password="ruchi@1234",  # your password
    database="testdb"     # make sure this database exists
)

# Create cursor object
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INT PRIMARY KEY,
    name VARCHAR(50),
    marks INT
)
""")

print("Table created successfully")

# Insert records
query = "INSERT INTO students (id, name, marks) VALUES (%s, %s, %s)"
values = [
    (1, "Alice", 85),
    (2, "Bob", 90),
    (3, "Charlie", 78)
]

cursor.executemany(query, values)

# Commit changes
conn.commit()

print("Records inserted successfully")

# Close connection
cursor.close()
conn.close()