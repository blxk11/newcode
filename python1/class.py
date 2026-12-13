class Employee:
    company = "ABC Technologies"
    
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
        
Employee.change_company("Google")

print(Employee.company)