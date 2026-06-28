#----------------------------------------------------------
#-- Object Oriented Programming => Multiple Inheritance--
#----------------------------------------------------------


class BaseOne:
    def __init__(self):
        print("Base One")
    def funcOne(self):
        print("One")    
class BaseTwo:
    def __init__(self):
        print("Base Two")
    def funcTwo(self):
        print("Two")  
class Derived(BaseOne,BaseTwo):
    def __init__(self):
        pass        

my_var = Derived()

print(Derived.mro())   # [<class '__main__.Derived'>, <class '__main__.BaseOne'>, <class '__main__.BaseTwo'>, <class 'object'>]

print(my_var.funcOne)   # <bound method BaseOne.funcOne of <__main__.Derived object at 0x0000021E5726CC20>> 
print(my_var.funcTwo)  # <bound method BaseTwo.funcTwo of <__main__.Derived object at 0x0000021E5726CC20>>

my_var.funcOne()    # One  
my_var.funcTwo()    # Two 