# class Student:
#     def __init__(self,name,age,marks):
#         self.name = name
#         self.age = age
#         self.marks = marks
        
#     def display(self):
#         print(f"Student name is {self.name} age {self.age} and his marks are {self.marks}")
        
#     def check_result(self):
#         if self.marks >= 40:
#             print("Pass")
#         else:
#             print("fail")
# student1 = Student("John",21,41)
# student2 = Student("martha",22,39)
# student3 = Student("max",21,88)

# student1.display()
# student1.check_result()
# student2.display()
# student2.check_result()
# student3.display()
# student3.check_result()


class Employee:
    company = "Google"
    def __init__(self,name,salary,department):
        self.name = name
        self.salary = salary
        self.department = department
        
    def display(self):
        print(f"Employee name {self.name}, Employee salary{self.salary} and Employee department{self.department}, company name {self.company}")
        
    def check_salary(self):
        if self.salary >= 25000:
            print("Good Salary")
        else:
            print("Low Salary")
            
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
emp1 = Employee("john",27000,"AI")
emp2 = Employee("martha",15000,"HR")
emp3 = Employee("max",40000,"ML")


Employee.change_company("microsoft")

emp1.display()
emp1.check_salary()
emp2.display()
emp2.check_salary()
emp3.display()
emp3.check_salary()