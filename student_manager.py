from student import Student
from logger import logger


class StudentManager:

    def __init__(self):
        self.students = {}

    def validate_id(self, student_id):
        return student_id.isdigit()

    def validate_name(self, name):
        return name.strip() != ""

    def validate_age(self, age):
        return age.isdigit() and 5 <= int(age) <= 100

    def add_student(self):
        try:
            student_id = input("Enter Student ID: ")

            if not self.validate_id(student_id):
                print("Invalid ID")
                return

            name = input("Enter Name: ")

            if not self.validate_name(name):
                print("Invalid Name")
                return

            age = input("Enter Age: ")

            if not self.validate_age(age):
                print("Invalid Age")
                return

            student = Student(student_id, name, int(age))
            self.students[student_id] = student

            logger.info("Student Added")
            print("Student added successfully!")

        except Exception as e:
            logger.error(e)
            print("Something went wrong.")

    def view_students(self):
        if len(self.students) == 0:
            print("No students found.")
            return

        for student in self.students.values():
            print("------------------------")
            print("ID:", student.student_id)
            print("Name:", student.name)
            print("Age:", student.age)

    def search_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            student = self.students[student_id]
            print("ID:", student.student_id)
            print("Name:", student.name)
            print("Age:", student.age)
        else:
            print("Student not found.")

    def update_student(self):
        student_id = input("Enter Student ID: ")

        if student_id not in self.students:
            print("Student not found.")
            return

        name = input("Enter New Name: ")
        age = input("Enter New Age: ")

        if not self.validate_name(name):
            print("Invalid Name")
            return

        if not self.validate_age(age):
            print("Invalid Age")
            return

        self.students[student_id].name = name
        self.students[student_id].age = int(age)

        logger.info("Student Updated")
        print("Student updated successfully!")

    def delete_student(self):
        student_id = input("Enter Student ID: ")

        if student_id in self.students:
            del self.students[student_id]
            logger.info("Student Deleted")
            print("Student deleted successfully!")
        else:
            print("Student not found.")

    def run(self):
        while True:
            print("\n===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter your choice: ")

            if choice == "1":
                self.add_student()

            elif choice == "2":
                self.view_students()

            elif choice == "3":
                self.search_student()

            elif choice == "4":
                self.update_student()

            elif choice == "5":
                self.delete_student()

            elif choice == "6":
                print("Thank you for using Student Management System!")
                break

            else:
                print("Invalid Choice! Please try again.")