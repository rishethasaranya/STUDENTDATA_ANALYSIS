from student import Student
from database import insert_student, get_students
from attendance_stack import AttendanceStack

def add_student():
    name = input("Enter Name: ")
    roll = input("Enter Roll Number: ")
    marks = list(map(int, input("Enter Marks (comma separated): ").split(",")))

    student = Student(name, roll, marks)
    insert_student(student.to_dict())
    print("Student Added Successfully!")

def view_students():
    students = get_students()
    for s in students:
        print(s)

while True:
    print("\n1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        view_students()
    elif choice == "3":
        break
    else:
        print("Invalid Choice")
