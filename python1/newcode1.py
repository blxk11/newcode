class ParkingSystem:
    def __init__(self,floors,spot,vehicle_type):
        self.floors = floors
        self.spot = spot
        self.vehicle_type = vehicle_type
        self.available = True
        
    def vehicle_spot(self,amount):
        if self.available:
            self.available = False
            print("Spot Available")
            if self.vehicle_type == "Bus":
                print("Vehicle fees 250rs")
                fees = amount
                if amount <=0:
                    print("Enter the correct fees")
                else:
                    
        else:
            print("spot not available")        
            