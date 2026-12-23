class Payment:
    def __init__(self,amount):
        self.amount = amount
        
    def process_payment(self):
        print("Processing payment")
    
class CreditCard(Payment):
    def __init__(self,amount):
        super().__init__(amount)
        
    def process_payment(self):
        super().process_payment()
        print(f"Credit card payment proceed {self.amount}")
class Upi(Payment):
    def __init__(self,amount):
        super().__init__(amount)
        
    def process_payment(self):
        
        print(f"Upi payment proceed  {self.amount}")
        
payment = [Upi(1000),CreditCard(2000)]

for i in payment:
    i.process_payment()