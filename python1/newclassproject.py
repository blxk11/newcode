class Vehicle:
    def __init__(self,brand,model):
        self.brand = brand
        self.model = model
        
    def display(self):
        print(f"Brand name {self.brand}")
        print(f"Model name {self.model}")
        
class Car(Vehicle):
    def __init__(self,fuel_type,brand,model):
        super().__init__(brand,model)
        self.fuel_type = fuel_type
        
    
    def display(self):
        super().display()
        print(f"Fuel Type {self.fuel_type}")
        
    
car1 = Car("Diesel", "BMW", "M4")
car1.display()