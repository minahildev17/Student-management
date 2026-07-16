
from student import Student
from logger import logger

students = {}


def validate_id(student_id):
    return student_id.isdigit()


def validate_name(name):
    return len(name.strip()) > 0


def validate_age(age):
    return age.isdigit() and 5 <= int(age) <= 100


def add_student():
    try:
        student_id = input("Enter Student ID: ")

        if not validate_id(student_id):
            raise ValueError("Student ID must contain only digits.")

        if student_id in students:
            raise ValueError("Student ID already exists.")

        name = input("Enter Name: ")

        if not validate_name(name):
            raise ValueError("Name cannot be empty.")

        age = input("Enter Age: ")

        if not validate_age(age):
            raise ValueError("Age must be between 5 and 100.")

        students[student_id] = Student(student_id, name, int(age))

        logger.info(f"Added student {student_id}")

        print("Student added successfully.")

    except Exception as e:
        logger.error(str(e))
        print("Error:", e)


def view_students():
    if not students:
        print("\nNo students found.\n")
        return

    print("\nStudent List")
    print("-" * 40)

    for student in students.values():
        print(student)

    print()


def delete_student():
    try:
        student_id = input("Enter Student ID to delete: ")

        if student_id not in students:
            raise ValueError("Student not found.")

        del students[student_id]

        logger.info(f"Deleted student {student_id}")

        print("Student deleted successfully.")

    except Exception as e:
        logger.error(str(e))
        print("Error:", e)


def search_student():
    try:
        student_id = input("Enter Student ID: ")

        if student_id not in students:
            raise ValueError("Student not found.")

        print(students[student_id])

    except Exception as e:
        logger.error(str(e))
        print("Error:", e)


def menu():

    while True:

        print("""
========= Student Management =========

1. Add Student
2. View Students
3. Search Student
4. Delete Student
5. Exit

======================================
""")

        choice = input("Enter choice: ")

        if choice == "1":
            add_student()

        elif choice == "2":
            view_students()

        elif choice == "3":
            search_student()

        elif choice == "4":
            delete_student()

        elif choice == "5":
            print("Goodbye!")
            logger.info("Application Closed")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    logger.info("Application Started")
    menu()