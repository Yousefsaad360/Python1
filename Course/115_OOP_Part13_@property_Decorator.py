#------------------------------------------------------
#-- Object Oriented Programming => @Property Decorator
#------------------------------------------------------
# @property ==> بتخلي الميثود زيها زي الأتربيوت بالظبط


class Member:
    def __init__(self,name,age):
        self.name = name
        self.age = age 
    def say_hello(self):
        return f"Hello {self.name}"
    @property
    def get_age_inDays(self):
        return self.age * 365    
    

one = Member("Yousef" , 24)

print(one.name)  # Yousef   
print(one.age)   # 24
# print(one.get_age_inDays())   # TypeError: 'int' object is not callable ==> علشان حطينا @property
print(one.get_age_inDays)   # 8760