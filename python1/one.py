# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
# class Rectangle(Shape):
#     def __init__(self,length,width):
#         self.length = length 
#         self.width = width
    
#     def area(self):
#         return self.length * self.width

# class Circle(Shape):
    
#     def __init__(self,radius):
#         self.radius = radius
#     def area(self):
#         return 3.14 * self.radius * self.radius
    
# shape = [Rectangle(10,5),Circle(5)]
# for i in shape:
#     print(i.area())    
    
        
        
class Employee:
    def __init__(self,name,employee_id,salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary 
        
    def display(self):
        print(f"Employee name {self.name}")
        print(f"Employee id {self.employee_id}")
        print(f"Employee salary {self.salary}")
        
class Manager(Employee):
    def __init__(self,name,employee_id,salary,department):
        super().__init__(name,employee_id,salary)
        self.department = department
        
    def display(self):
        super().display()
        print(f"Department is {self.department}")
        
emp = Manager("john",101,10000,"ai")
emp.display()