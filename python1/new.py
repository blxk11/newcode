class Employee:
    company = "google"
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
        
    def display(self):
        print(f"name {self.name}, salary {self.salary},company {self.company}")
        
obj = Employee("John",12000)
obj.display()