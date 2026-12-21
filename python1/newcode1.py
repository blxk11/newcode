class Vehicle:
    def __init__(self,name,registration,rental_price):
        self.name = name
        self.registration = registration
        self.rental_price = rental_price
        self.available = True    
    def rent_vehicle(self):
        if self.available:
            self.available = False
            print("Vehicle succesfully rented")
            
        else:
            print("Vehcile not rented")
            
    def return_vehicle(self):
        if not self.available:
            self.available = True
            print("Vehicle succesfully retuned")
            
        else:
            print("vehicle not retuned") 
            
    def calculate_cost(self,days) :
        if days <= 0:
            print("days must be greater than zero")
            
        else:
            total = self.rental_price * days 
            return total
        
    def display(self):
        print(f"Vehicle name {self.name}")
        print(f"registration {self.registration}") 
        print(f"price per day {self.rental_price}")  
        
        if self.available:
            print("status avaialable")
        else:
            print("status rented") 
            
vehicle1 = Vehicle("swift","KL23452",1000) 

vehicle1.display()
vehicle1.rent_vehicle()   
            