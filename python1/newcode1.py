class ATM:
    def __init__(self,name,pin,balance):
        self.name = name
        self.__pin = pin
        self.__balance = balance
        
    def pin1(self,new_pin):
        if self.__pin != new_pin:
            print("Pin not verified")
            
class Money(ATM):
    def __init__(self,name,pin,balance):
        super().__init__(name,pin,balance)
        
            
    def withdrawn(self,new_pin,amount,pin):
        super().pin1(new_pin,pin)
        
        if new_pin == self.__pin:
            if amount > self.__balance:
                print("NOt enough money")
            else:
                self.__balance = self.__balance - amount
                print(f"Money withdrawn {amount}")
            
    def check(self):
        print(f"Current balance {self.__balance}")
        
    def display(self):
        print(f"Account holder {self.name}")
        print(f"Pin number {self.__pin}")
        print(f"Account balance {self.__balance}")
        
money = Money("john",2341,5000)
money.pin1(2456)
money.withdrawn(2343,2000,3425)
money.check()
money.display()