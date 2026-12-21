class Patient:
    def __init__(self,name,id,age,disease):
        self.name = name
        self.id = id
        self.age = age
        self.disease = disease
        
    def update(self,new_disease):
        
        self.disease = new_disease
        print("Disease updated successfully")
           
    def display(self):
        print(f"patient name {self.name}")
        print(f"Patient Age {self.age}")
        print(f"patient id {self.id}")
        print(f"patient disease {self.disease}")
        
        
patient1 = Patient("john",191,45,"Nippa")
patient1.update("malaria")
patient1.display() 