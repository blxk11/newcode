# class Rectangle:
#     def __init__(self,length,width):
#         self.length = length
#         self.width = width
        
#     def area(self):
#         return self.length * self.width
        
#     def perimeter(self):
#         return 2 * (self.length + self.width)
        
# rectangle = Rectangle(5,4)
# print(rectangle.area())
# print(rectangle.perimeter())


# class BankAccount:
#     def __init__(self,account_holder,balance):
#         self.account_holder = account_holder
#         self.balance = balance
        
#     def deposit(self,amount):
#         self.balance = self.balance + amount
         
#     def withdraw(self,amount):
#         if amount > self.balance:
#             print("Insufficent balance")
#         else:
#             self.balance = self.balance - amount
#     def display_balance(self):
#         print(f"account holder{self.account_holder} has {self.balance} money")
        
# money1 = BankAccount("John",1000)
# money1.deposit(100)
# money1.withdraw(200)
# money1.display_balance()


# class Employee:
#     def __init__(self,name,salary,bonus):
#         self.name = name
#         self.salary = salary
#         self.bonus = bonus
        
#     def calculate_salary(self):
#         return self.salary + self.bonus
        
#     def display_details(self):
#         total_salary = self.calculate_salary()
#         print(f"employee name {self.name},total salary{total_salary}")
        
# emp1 = Employee("john",10000,2000)
# emp1.display_details()



        
        

# class Car:
#     def __init__(self, brand, model, fuel):
#         self.brand = brand
#         self.model = model
#         self.fuel = fuel

#     def start(self):
#         if self.fuel > 0:
#             print("Car started")
#         else:
#             print("Not enough fuel")

#     def drive(self, distance):
#         fuel_needed = distance / 10

#         if fuel_needed <= self.fuel:
#             self.fuel = self.fuel - fuel_needed
#             print(f"Car drove {distance} km")
#         else:
#             print("Insufficient fuel")

#     def refuel(self, amount):
#         self.fuel = self.fuel + amount

#     def display_status(self):
#         print(f"Car brand: {self.brand}")
#         print(f"Car model: {self.model}")
#         print(f"Remaining fuel: {self.fuel}")


# car = Car("Toyota", "Innova", 10)

# car.start()
# car.drive(30)
# car.refuel(5)
# car.display_status()


# class Book:
#     def __init__(self,title,author,is_available):
#         self.title = title 
#         self.author = author
#         self.is_available = is_available
        
#     def  info(self):
#         print(f"Books title {self.title}")
#         print(f"Authors name {self.author}")
#         print(f"Is available {self.is_available}")
        
#     def borrow_book(self):
#         if self.is_available:
#             self.is_available = False
#             print("Book borrowed successfully")
#         else:
#             print("Book is not available")
            
#     def return_book(self):
#         self.is_available = True
#         print("Book returned successfully")            
    
    
# book1 = Book("Python Basics", "John", True)

# book1.info()
# book1.borrow_book()
# book1.info()
# book1.return_book()
# book1.info()



class Product:
    def __init__(self,name,price,quality):
        self.name = name
        self.price = price
        self.quality = quality
        
    def calculate_total(self):
        return self.price * self.quality
    
    def update_quality(self,new_quality):
        self.quality = new_quality
        
    def display_product(self):
        print(f"Name is {self.name}")
        print(f"Price is {self.price}")
        print(f"Quality is {self.quality}")
        print(f"Total is {self.calculate_total()}")
        

product1 = Product("Laptop", 50000, 2)

product1.display_product()

product1.update_quality(3)

product1.display_product()





