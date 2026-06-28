#-------------------------------------------------------
#-- Object Oriented Programming => Getters & Setters --
# ------------------------------------------------------

class Member:
    def __init__(self,name):
        self.__name = name 
    def say_hello(self):
        return f"Hello {self.__name}"
    def get_name(self): # Getter
        return self.__name
    def set_name(self,new_name): # Setter
        self.__name = new_name   

one = Member("Yousef")

print(one.get_name()) # Yousef
one.set_name("Said")
print(one.get_name())   # Said     