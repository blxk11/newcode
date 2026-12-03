class Student:
    def __init__(self, name,age,course):
        self.name = name
        self.age = age
        self.course = course
        
    def display(self):
        print(self.name,self.age,self.course)
    
student1 = Student("mathra",21,"python")
student2 = Student("john",22,"java")
student3 = Student("max",22,"react")
student1.display()
student2.display()
student3.display()