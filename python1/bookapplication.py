#design a user class with private email and password implemet email and password validation 
from abc import ABC, abstractmethod
class User(ABC):
    def __init__(self,email,password):
        self.__email = email
        self.__password = password
       
    @abstractmethod 
    def email(self,new_email):
        if len(new_email) == self.__email:
            print(f"Email matched")
        else:
            print("Please enter vaild email")
            
    def password(self,new_password):
        if len(new_password) >= 10:
            if self.__password == new_password:
                print("Password matches")
        else:
            print("Enter vaild password")
            
        
    def display(self):
        print(f"Email {self.__email}")
        print(f"Password{self.__password}")
        
user1 = User("vyshnavkv106@gmail.com",'vaishnav123')
user1.email("vyshnavkh106@gamil.com")
user1.password("vaisnav657786")
