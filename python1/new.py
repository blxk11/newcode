class Vehicle:
    def start(self):
        print("vehicle started")
    
class Car(Vehicle):
    pass

car = Car()
car.start()