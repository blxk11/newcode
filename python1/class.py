class Rectangle:
    def __init__(self,length,width):
        self.length = length
        self.width = width
        
    def area(self):
        return self.length * self.width
    
    def parameter(self):
        return 2 * (self.length + self.width)
    
    def display(self):
        area1 = self.area()
        parameter1 = self.parameter()
        print(f"Area is {area1}")
        print(f"parameter is {parameter1}")
        
rectangle = Rectangle(10,5)

print(rectangle.area())
print(rectangle.parameter())
rectangle.display()