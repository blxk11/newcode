class Calculator:
    def __init__(self,num,num1):
        self.num = num
        self.num1 = num1
        
    def addition(self):
        return self.num + self.num1
    
    def subtraction(self):
        return self.num - self.num1
    
    def multiply(self):
        return self.num * self.num1
    def division(self):
        try:
            return self.num / self.num1
        except ZeroDivisionError:
            return "Cannot divisible"
        
    def display(self):
        add = self.addition()
        sub = self.subtraction()
        multi = self.multiply()
        div = self.division()
        
        print(f"addition {add}")
        print(f"subtraction {sub}")
        print(f"multiply {multi}")
        print(f"division {div}")

numbers = Calculator(10,6)
number = Calculator(10,0)
numbers.display()      
number.display()     
    