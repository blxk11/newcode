class Student:
    school = "ABC school"
    
    def __init__(self,name):
        self.name = name
        
    def display(self):
        print(f"Name is {self.name} and school is {self.school}")
        
student1 = Student("john")
student2 = Student("Alex")

student1.display()
student2.display()