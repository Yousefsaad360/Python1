#------------------------------------------------------
#-- Object Oriented Programming => Encapsulation--
#------------------------------------------------------

# Encapsulation 
# - Restrict Access To The Data Stored in Attributes and Method
# Public 
# - Every Attribute and Method That We Used So Far Is Public
# - Attributes and Method Can Be Modified and Run From EveryWhere
# - Inside Or Outside The Class
# Protected 
# - Attributes and Method Can Be Accessed From Within The Class And Sub Classes
# - Attributes and Methods Prefixed with one Underscore _
# Private 
# - Attributes and Methods Can Be Accessed From Within The Class Or Object Only
# - Attributes Cannot Be Modified From Outside The Class
# - Attributes and Methods Prefixed With Two Underscores __
#------------------------------------------------------------------------------------
# Attributes = Varibales = Properties
#---------------------------------------------------------------- ------ -

# # Public 

# class A:
#     def __init__(self,name):
#         self.name = name 
        
# # one = A("Yousef")
# # print(one.name) # Yousef

# class B(A):
#     pass

# one = B("Yousef")
# print(one.name) # Yousef


# Protected 

# class A:
#     def __init__(self,name):
#         self._name = name 
        
# # one = A("Yousef")
# # print(one.name) # Yousef

# class B(A):
#     pass

# one = B("Yousef")
# print(one._name) # Yousef  
        
# private 

# Public 

class A:
    def __init__(self,name):
        self.__name = name 
    
    def say_helo(self):
        return f"Hello {self.__name} "    
# one = A("Yousef")
# print(one.name) # Yousef

class B(A):
    pass


one = A("Yousef")
print(one.say_helo())       # Hello Yousef 


print(one._A__name)  # Yousef