#Task1
class BankAccount:
    def __init__(self,balance):
        self.balance = balance
        
    def deposit(self,amount):
        self.balance = self.balance + amount
        
    def withdraw(self,amount):
        self.balance = self.balance - amount
        
    def disp_balance(self):
        print(self.balance)
        
print("Task1 output")
money = BankAccount(1000)
money.deposit(100)
money.withdraw(200)
money.disp_balance()

#Task2

class Employee:
    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary
        
    def display(self):
        print(f"Employee name{self.name}, employee id {self.id}, employee salary{self.salary}")
        
emp1 = Employee("Max",2002,15000)
emp2 = Employee("John",2007,18000)
print("Task 2 output")
emp1.display()
emp2.display()