class Student:
    def __init__(self, name, matric_no, department):
        self.name = name
        self.matric_no = matric_no
        self.department = department

    def study(self):
        print(f"{self.name} is studying")


    def go_to_class(self):
        print(f"{self.name} is going to class")



student1 = Student("Bimbo", "MEE/2023/640", "Mechanical Engineering")
student2 = Student("Ama", "MCT/2025/003", "Mechatronics Engineering")

students = [student1, student2]

for student in students:
    student.study()
    student.go_to_class()
