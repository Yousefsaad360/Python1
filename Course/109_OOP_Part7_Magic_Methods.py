#-------------------------------------------------------
#-- Object Oriented Programming => Magic Methods
#-------------------------------------------------------
# Everything in Python is An Object
# __init__ Called Automatically When Instantiating Class
# self.__class__ the class to which a class instance belongs
# __str__ Gives a Human-Readable Output of The Object
# __len__ Returns The length of the container 
#         Called When We Use The Built-in len() Function on the Object
#---------------------------------------------------------------------

class Skill:
    def __init__(self):
        self.skills = ["Html","Css","Js"]
    
    def __str__(self):
        return f"MY skills is => {self.skills}"

    def __len__(self):
        return len(self.skills)
    
profile = Skill()

print(profile) # MY skills is => ['Html', 'Css', 'Js']
print(len(profile))  # 3
    
profile.skills.append("Python")    
profile.skills.append("Sql")    

print(len(profile))         # 5