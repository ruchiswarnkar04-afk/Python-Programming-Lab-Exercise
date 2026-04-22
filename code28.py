# Program to update and delete records in MySQL table

import mysql.connector # type: ignore

# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",          # your username
    password="password",  # your password
    database="testdb"
)

# Create cursor object
cursor = conn.cursor()

# -------------------------------
# UPDATE RECORD
# -------------------------------
update_query = "UPDATE students SET marks = %s WHERE id = %s"
update_values = (95, 1)   # Update marks of student with id=1

cursor.execute(update_query, update_values)
conn.commit()

print("Record updated successfully")

# -------------------------------
# DELETE RECORD
# -------------------------------
delete_query = "DELETE FROM students WHERE id = %s"
delete_value = (3,)   # Delete student with id=3

cursor.execute(delete_query, delete_value)
conn.commit()

print("Record deleted successfully")

# Close connection
cursor.close()
conn.close()