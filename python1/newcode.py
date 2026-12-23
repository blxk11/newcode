class Employee:
    def __init__(self,name,employee_id,salary):
        self.name = name
        self.employee_id = employee_id
        self.__salary = salary
        
    @property
    def salary(self):
        return self.__salary
    
    def display(self):
        print(f"Employee name {self.name}")
        print(f"Employee id {self.employee_id}")
        print(f"Employee salary {self.salary}")
        
    def increased(self,percentage):
        if percentage <= 0:
            print("Value must be greater than zero")
        else:
            
            increase = self.__salary * percentage / 100
            self.__salary = self.__salary + increase
            print(f"Salary after bonus {self.salary}")
        
emp = Employee("john",101,10000)
emp.display()
emp.increased(5)
    