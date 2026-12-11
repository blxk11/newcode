class Employee:
    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary
    def annual_salary(self):
        return self.salary * 12
    
    def display(self):
        annual = self.annual_salary()
        print(f"Name is {self.name}")
        print(f"Id is {self.id}")
        print(f"monthly salary {self.salary}")
        print(f"Annual salary {annual}")
        
emp = Employee("john",123,10000)
emp.display()