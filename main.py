import csv
import os
FILE = "students.csv"

def add_student():
    roll = input("Enter Roll No: ")
    name = input("Enter Name: ")
    course = input("Enter Course: ")
    marks = input("Enter Marks: ")
    with open(FILE, "a", newline="") as f:
        w = csv.writer(f)
        w.writerow([roll, name, course, marks])
    print("Student added successfully!")

def view_students():
    if not os.path.exists(FILE):
        print("No students found!")
        return
    with open(FILE) as f:
        for row in csv.reader(f):
            print(row)

def search_student():
    roll = input("Enter Roll No to search: ")
    with open(FILE) as f:
        for row in csv.reader(f):
            if row and row[0] == roll:
                print("Found:", row)
                return
    print("Student not found!")

while True:
    print("\n--- Student Management ---")
    print("1. Add Student")
    print("2. View Students")
    print("3. Search Student")
    print("4. Delete Student")
    print("5. Exit")
    ch = input("Enter your choice: ")
    if ch == "1":
        add_student()
    elif ch == "2":
        view_students()
    elif ch == "3":
        search_student()
    elif ch == "5":
        print("Exiting... Goodbye!")
        break
    else:
        print("Invalid choice!")
