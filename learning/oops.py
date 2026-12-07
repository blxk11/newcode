# class BankAccount:
#     def __init__(self,balance):
#         self.balance = balance
        
#     def deposit_money(self,amount):
#         self.balance = self.balance + amount
    
#     def withdraw_money(self,amount):
#         self.balance = self.balance - amount
        
#     def display(self):
#         print(self.balance)
        
# money1 = BankAccount(1000)
# money1.deposit_money(100)
# money1.withdraw_money(200)
# money1.display()

# class Employee:
#     def __init__(self,name,id,salary):
#         self.name = name
#         self.id = id
#         self.salary = salary
        
#     def annual_salary(self):
#         return self.salary * 12
        
#     def display(self):
#         total_salary = self.annual_salary()
#         print(f"Employee name{self.name}, employee id {self.id},salary{total_salary}")
        
# emp1 = Employee("john",345,10000)
# emp1.display()


# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width 
#     def area(self):
#         return self.length * self.width
#     def parameter(self):
#         return 2 * (self.length + self.width)
    
#     def display(self):
#         area1 = self.area()
#         parameter1 = self.parameter()
#         print(f"Area is {area1}")
#         print(f"parameter is {parameter1}")
# rectangle = Rectangle(10,5)
# rectangle.display()


# class Calculator:
#     def __init__(self,num1, num2):
        
#         self.num1 = num1
#         self.num2 = num2
        
#     def addition(self):
#         return self.num1 + self.num2
    
#     def subtraction(self):
#         return self.num1 - self.num2
    
#     def multiply(self):
#         return self.num1 * self.num2
    
#     def division(self):
#         try:
#             return self.num1 / self.num2
#         except ZeroDivisionError:
#             print("Cannot Divisible")
            
        
#     def display(self):
#         Add = self.addition()
#         Sub = self.subtraction()
#         Mult = self.multiply()
#         div = self.division()
#         print(f"Addition {Add}")
#         print(f"Subtraction {Sub}")
#         print(f"Multiplication {Mult}")
#         print(f"Division {div}")
        
# numbers = Calculator(1,5)
# numbers1 = Calculator(10,0)
# numbers.display()
# numbers1.display()




# class BankAccount:
#     def __init__(self,balance):
#         self.__balance = balance
        
#     @property
#     def bank_balance(self):
#         return self.__balance
#     @bank_balance.setter
#     def bank_balance(self,new_balance):
#         if new_balance >= 0:
#             self.__balance = new_balance
#         else:
#             print("Invalid balance")
        
# account = BankAccount(10000)
# account.bank_balance = 5000
# print(account.bank_balance)

# account.bank_balance = -1000
# print(account.bank_balance)


class PasswordManager:
    def __init__(self,password):
        self.__password = password
        
    @property
    def password_view(self):
        return self.__password
    @password_view.setter
    def password_view(self,new_password):
        if len(new_password) >= 8:
            self.__password = new_password
            print("Password update successfully")
        else:
            print("Password must contain at least 8 characters")
                    
password1 = PasswordManager("12345678")
password1.__password = "newpassword123"
print(password1.password_view)
password1.pa