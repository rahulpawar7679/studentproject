class Student:
    def __init__(self, roll_no, name, age, course, marks):
        self.roll_no = roll_no
        self.name = name
        self.age = age
        self.course = course
        self.marks = marks

    def calculate_grade(self):
        if self.marks >= 90:
            return "A+"
        elif self.marks >= 80:
            return "A"
        elif self.marks >= 70:
            return "B"
        elif self.marks >= 60:
            return "C"
        elif self.marks >= 50:
            return "D"
        else:
            return "F"

    def display(self):
        print(f"Roll No: {self.roll_no}, Name: {self.name}, Age: {self.age}, "
              f"Course: {self.course}, Marks: {self.marks}, Grade: {self.calculate_grade()}")


class StudentManagementSystem:
    def __init__(self):
        self.students = []

    def add_student(self):
        roll_no = int(input("Enter Roll No: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = float(input("Enter Marks: "))

        student = Student(roll_no, name, age, course, marks)
        self.students.append(student)
        print("Student added successfully.\n")

    def view_students(self):
        if not self.students:
            print("No students found.\n")
        else:
            for student in self.students:
                student.display()
            print()

    def search_student(self):
        roll_no = int(input("Enter Roll No to search: "))
        for student in self.students:
            if student.roll_no == roll_no:
                print("Student found:")
                student.display()
                return
        print("Student not found.\n")

    def update_student(self):
        roll_no = int(input("Enter Roll No to update: "))
        for student in self.students:
            if student.roll_no == roll_no:
                student.name = input("Enter new name: ")
                student.age = int(input("Enter new age: "))
                student.course = input("Enter new course: ")
                student.marks = float(input("Enter new marks: "))
                print("Student updated successfully.\n")
                return
        print("Student not found.\n")

    def delete_student(self):
        roll_no = int(input("Enter Roll No to delete: "))
        for student in self.students:
            if student.roll_no == roll_no:
                self.students.remove(student)
                print("Student deleted successfully.\n")
                return
        print("Student not found.\n")

    def menu(self):
        while True:
            print("===== Student Management System =====")
            print("1. Add Student")
            print("2. View Students")
            print("3. Search Student")
            print("4. Update Student")
            print("5. Delete Student")
            print("6. Exit")

            choice = input("Enter choice: ")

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
                print("Exiting...")
                break
            else:
                print("Invalid choice\n")


# Run program
sms = StudentManagementSystem()
sms.menu()