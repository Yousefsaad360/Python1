#------------------------------------------------
#--- Object Oriented Programming => Inheritance --
# ----------------------------------------------------=
class Food:
    def __init__(self,name):
        self.name = name
        print(f"{self.name} is Created From Base Class")
    
    def eat(self):
        print(f"{self.name} eat from the Base Class ")
        
eaten = Food("Pizza")
eaten.eat()     

class Apple(Food):
    def __init__(self, name,amount):
        super().__init__(name)
        self.amount = amount
        print(f"{self.name} From Delvired Class and his amount is {self.amount}") 
        

ap = Apple("Apple",600)          
        
        