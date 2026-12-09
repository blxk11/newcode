class Student:
    def __init__(self,marks):
        self.__marks = marks
        
    @property
    def student_marks(self):
        return self.__marks
    
    @student_marks.setter
    def student_marks(self,new_marks):
        if new_marks >= 0 and new_marks <= 100:
            self.__marks = new_marks
        else:
            print("Marks not defined")
            
student = Student(70)
print(student.student_marks)
student.student_marks = 101
print(student.student_marks)