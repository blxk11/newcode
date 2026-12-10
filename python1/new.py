class Employee:
    company = "google"
    
    @classmethod
    def change_company(cls,new_company):
        cls.company = new_company
        
Employee.change_company("microsoft")
print(Employee.company)
        