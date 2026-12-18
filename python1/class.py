# class Person:
#     def __init__(self,name):
#         self.name = name
        
#     def display_name(self):
#         print(f"Name {self.name}")
        
# class Student(Person):
#     def __init__(self,name):
#         super().__init__(name)
#         self.grade = grade
        
        
#     def display_grade(self):
#         print(f"Grade is {self.grade}")
        
# student1 = Student("john",30)
# student1.display_name()
# student1.display_grade()
        
        
# class Animal:
#     def __init__(self,name):
#         self.name = name
        
# class Dog(Animal):
#     def __init__(self,name):
#         super().__init__(name)
        
#     def display(self):
#         print(f"Dogs name {self.name}")
        
# dog = Dog("timmy")
# dog.display()


# class Vehicle:
#     def start(self):
#         print("vehicle is starting")
        
# class Car(Vehicle):
#     def start(self):
#         print("car is starting")
        
# car = Car()
# car.start()


# class Father:
#     def father_quality(self):
#         print("Hardworking")
        
# class Mother:
#     def mother_quality(self):
#         print("caring")
        
# class Child(Father,Mother):
#     pass

# children = Child()
# children.father_quality()
# children.mother_quality()



# class Grandparent:
#     def grandparent_info(self):
#         print("Farmer")
# class Parent(Grandparent):
#     def parent_info(self):
#         print("Business")
# class Child(Parent):
#     def child_info(self):
#         print("Study")
# child1 = Child()
# child1.grandparent_info()
# child1.parent_info()
# child1.child_info()


# class Shape:
#     def display(self):
#         print("This is a shape")
        
    
# class Rectangle(Shape):
#     pass

# class Circle(Shape):
#     pass

# circle = Circle()
# rectangle = Rectangle()
# circle.display()
# rectangle.display()



# class Employee:
#     def __init__(self,name,salary):
#         self.name = name
#         self.salary = salary
        
#     def display(self):
#         print(f"Employee Name {self.name}")
#         print(f"Employee salary {self.salary}")
        
# class Manager(Employee):
#     def __init__(self,name,salary,department):
#         super().__init__(name,salary)
#         self.department = department
        
#     def display(self):
#         super().display()
#         print(f"Department {self.department}")
    
# details = Manager("john",12000,"AI")
# details.display()


# class Bank:
#     def interest_rate(self):
#         return 5
    
# class SBI(Bank):
#     def interest_rate(self):
#         return 7
# class HDFC(Bank):
#     def interest_rate(self):
#         return 8
    
# sbi = SBI()
# hdfc = HDFC()
# print(sbi.interest_rate())
# print(hdfc.interest_rate())


class Father:
    def __init__(self,father_name):
        self.father_name = father_name
        
class Mother:
    def __init__(self,mother_name):
        self.mother_name = mother_name
        
class Child(Father,Mother):
    def __init__(self,father_name,mother_name):
        Father.__init__(self,father_name)
        Mother.__init__(self,mother_name)
    def display(self):
        print(f"Father name is {self.father_name}")
        print(f"Mother name is {self.mother_name}")
        
child = Child("John","Martha")
child.display()