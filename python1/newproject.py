class Animal:
    def sound(self):
        pass
    
class Dog(Animal):
    def sound(self):
        print("Barks")
class Cat(Animal):
    def sound(self):
        print("meows")
        
dog1 = Dog()
cat1 = Cat()
dog1.sound()
cat1.sound()
