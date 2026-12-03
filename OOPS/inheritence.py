class Vehicle:
    def start_engine(self):
        print("Car")
        
class Car(Vehicle):
    def start_engine(self):
        print("BMW")
        
class Bike(Vehicle):
    def start_engine(self):
        print("honda")
        
print("task1 output")
car = Car()
bike = Bike()

car.start_engine()
bike.start_engine()

class Vehicle:
    def  start_engine(self):
        print("Vehicle engine stated")
        
    
class Car(Vehicle):
    def start_engine(self):
        super().start_engine()
        print("car engine started")
        
car = Car()
vehicle = Vehicle()

car.start_engine()

class Vehicle:
    def __str__(self):
        return "This is a Vehicle"
        
class Car(Vehicle):
    def __str__(self):
        return "This is a Car"
print("task2 output")
        
car = Car()
print(car)



class Shape:
    def create_shape(self):
        print("This is a shape")
        
class Rectangle(Shape):
    def create_shape(self):
        print("This is Rectangle")
    def __init__(self,length,width):
            self.length = length 
            self.width = width
            
    def area(self):
        return self.length * self.width
        
class Circle(Shape):
    def create_shape(self):
        print("This is Circle")
        
        
    def __init__(self,radius):
        self.radius = radius
        
    def area(self):
        return self.radius * self.radius *3.14
    
print("task3 output")
rectangle = Rectangle(10,4)
print(rectangle.area())    
circle = Circle(5)
print(circle.area())