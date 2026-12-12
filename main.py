
import sqlite3

# Connect to database
conn = sqlite3.connect("attendance.db")
cursor = conn.cursor()

# Create student table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id TEXT PRIMARY KEY,
    name TEXT,
    department TEXT,
    year TEXT
)
""")

conn.commit()

# Main Menu
print("\n================================")
print("     SMART ATTENDANCE SYSTEM")
print("================================")

print("1. Register Student")
print("2. View Students")
print("3. Exit")

choice = input("Enter your choice: ")

# Student Registration
if choice == "1":

    print("\n--- STUDENT REGISTRATION ---")

    student_id = input("Enter Student ID: ").strip()
    name = input("Enter Student Name: ").strip()
    department = input("Enter Department: ").strip().upper()
    year = input("Enter Year: ").strip()

    # Validate student details
    if not student_id or not name or not department or not year:
        print("\nAll fields are required!")

    elif not name.replace(" ", "").isalpha():
        print("\nEnter a valid student name!")

    elif department not in ["ECE", "CSE", "EEE", "MECH", "CIVIL"]:
        print("\nEnter a valid department!")

    elif year not in ["1", "2", "3", "4"]:
        print("\nEnter a valid year!")

    else:
        try:
            cursor.execute(
                "INSERT INTO students VALUES (?, ?, ?, ?)",
                (student_id, name, department, year)
            )

            conn.commit()

            print("\nStudent saved successfully!")

            print("\nStudent Details:")
            print("Student ID:", student_id)
            print("Name:", name)
            print("Department:", department)
            print("Year:", year)

        except sqlite3.IntegrityError:
            print("\nStudent ID already exists!")

# View Registered Students
elif choice == "2":

    print("\n--- REGISTERED STUDENTS ---")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:

        for student in students:
            print("\nStudent ID:", student[0])
            print("Name:", student[1])
            print("Department:", student[2])
            print("Year:", student[3])

    else:
        print("\nNo students registered.")

# Exit
elif choice == "3":

    print("\nThank you for using Smart Attendance System!")

else:

    print("\nInvalid choice! Please try again.")

# Close database
conn.close()
