class Student:
    def __init__(self, name, matric_no, department):
        self.name = name
        self.matric_no = matric_no
        self.department = department

    def study(self):
        print(f"{self.name} is studying")


    def go_to_class(self):
        print(f"{self.name} is going to class")

class Postgraduate(Student):
    def __init__(self, name, matric_no, department, supervisor):
        super().__init__(name, matric_no, department)
        self.supervisor = supervisor

    def write_thesis(self): 
        print(f"{self.name} is writing a thesis supervised by {self.supervisor}")

student1 = Student("Bimbo", "MEE/2023/640", "Mechanical Engineering")
student2 = Student("Ama", "MCT/2025/003", "Mechatronics Engineering")
student3 = Postgraduate("Busola", "CEN/2026/321", "Computer Engineering", "Mr.Azeta")
students = [student1, student2, student3]

for student in students:
    student.study()
    student.go_to_class()
    
student.write_thesis()
