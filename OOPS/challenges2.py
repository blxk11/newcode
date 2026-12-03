#task1
from abc import ABC, abstractmethod

class Animal(ABC):

    @abstractmethod
    def speak(self):
        pass


class Dog(Animal):
    def speak(self):
        print("Dog says Woof!")


class Cat(Animal):
    def speak(self):
        print("Cat says Meow!")

print("---------Task1 output---------")
dog = Dog()
cat = Cat()

dog.speak()
cat.speak()


#task2
from abc import ABC, abstractmethod

class PaymentGateway(ABC):

    @abstractmethod
    def pay(self, amount):
        pass


class PayPal(PaymentGateway):
    def pay(self, amount):
        print("Payment of", amount, "made using PayPal")


class Stripe(PaymentGateway):
    def pay(self, amount):
        print("Payment of", amount, "made using Stripe")

print("-----------Task2 Output--------")
paypal = PayPal()
stripe = Stripe()

paypal.pay(1000)
stripe.pay(2000)




#task3
class Student:

    school = "Knovista"

    def __init__(self, name):
        self.name = name

    # Instance method
    def display_name(self):
        print("Student name:", self.name)

    # Class method
    @classmethod
    def display_school(cls):
        print("School:", cls.school)

    # Static method
    @staticmethod
    def greet():
        print("Welcome to Python OOP!")


student = Student("Vaishnav")
print("---------Task3 Output--------")
student.display_name()
Student.display_school()
Student.greet()



#task4
class User:

    user_count = 0

    def __init__(self, name):
        self.name = name
        User.user_count += 1

    def display_count(self):
        print("Total users:", User.user_count)


user1 = User("John")
user2 = User("Alice")
user3 = User("Max")
print("---------Task4 Output--------")
user1.display_count()



#task5

class Validator:

    @staticmethod
    def validate_email(email):
        if "@" in email and "." in email:
            print("Valid email")
        else:
            print("Invalid email")


print("---------Task5 output--------")
Validator.validate_email("user@gmail.com")
Validator.validate_email("usergmail.com")
