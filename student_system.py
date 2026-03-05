class Student:
    def __init__(self, student_id, name, age, course):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.course = course

class StudentRegistrationSystem:
    def __init__(self):
        self.students = {}

    def add_student(self, student_id, name, age, course):
        if student_id in self.students:
            raise ValueError("Student ID already exists.")
        self.students[student_id] = Student(student_id, name, age, course)
        print(f"Added student: {name}")

    def delete_student(self, student_id):
        if student_id not in self.students:
            raise ValueError("Student ID not found.")
        del self.students[student_id]
        print(f"Deleted student ID: {student_id}")

    def list_students(self):
        if not self.students:
            print("No students registered.")
            return
        for student in self.students.values():
            print(f"ID: {student.student_id}, Name: {student.name}, Age: {student.age}, Course: {student.course}")

    def update_student(self, student_id, name=None, age=None, course=None):
        if student_id not in self.students:
            raise ValueError("Student ID not found.")
        student = self.students[student_id]
        if name:
            student.name = name
        if age:
            student.age = age
        if course:
            student.course = course
        print(f"Updated student ID: {student_id}")

# Example usage:
# system = StudentRegistrationSystem()
# system.add_student(1, 'John Doe', 20, 'Computer Science')
# system.list_students()