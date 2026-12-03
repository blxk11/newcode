class BankBalance:
    def __init__(self,balance):
        self.__balance = balance
        
    @property
    def balance(self):
        return self.__balance
    
    @balance.setter
    def balance(self,amount):
        if amount >= 0:
            self.__balance = amount
        else:
            print("Invalid balance")
    
print("Encapsulation Task1 output")
account = BankBalance(1000)
print(account.balance)
account.balance = 2000
print(account.balance)
account.balance = 0
print(account.balance)


class PasswordManager:
    
    def __init__(self,password):
        self.__password = password
        
    def set_password(self,password):
        if len(password) >= 8:
            self.__password = password
            print("password is updated")
        else:
            print("Password is to short")
            
print("Task2 output")
manager = PasswordManager("helloword")
manager.set_password("hiihrlo")                
manager.set_password("knovistatechnologies")        
                