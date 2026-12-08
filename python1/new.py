class Employee:
    def __init__(self,name,id,salary):
        self.name = name
        self.id = id
        self.salary = salary
    
    def annual_salary(self):
        return self.salary * 12
    
    def display(self):
        total_salary = self.annual_salary()
        print(f"Employee name {self.name}, employee id {self.id}, employee annual salary {total_salary}")
        
emp1 = Employee("john",123,10000)
emp1.display()