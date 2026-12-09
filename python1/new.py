class Shape:
    def area(self):
        print("This is a shape")
    
    
class Rectangle(Shape):
    def area(self,length,width):
        return length * width
    
class Circle(Shape):
    def area(self,radius):
        return 3.14 * radius * radius
    
rectangle = Rectangle()
circle = Circle()

print(rectangle.area(10,5))
print(circle.area(5))