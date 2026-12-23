from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass
class Rectangle(Shape):
    def __init__(self,length,width):
        self.length = length 
        self.width = width
    
    def area(self):
        return self.length * self.width

class Circle(Shape):
    
    def __init__(self,radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
    
shape = [Rectangle(10,5),Circle(5)]
for i in shape:
    print(i.area())    
    
        