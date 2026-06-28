#-----------------------------------------------------------
#-- Object Oriented Programming -----------
#--------------------------------------
# [01] Class is The Blueprint Or Constrtor Of The Object
# [02] Class Instantiate Means Create Instance of A Class
# [03] Instance => Object Created From Class And Have Their Methods And Attributes
# [04] Class Defined With Keyword Class 
# [05] Class Name Written With PascalCase [UpperCamelCase] Style
# [06] Class May Contains Methods and Attributes
# [07] When Creating Object Python Look For The Built In __init__ Method
# [08] __init__ Method Called Every Time You Create Object From Class
# [09] __init__ Method is Initialize The Data For Object
# [10] Any Method With Two Underscore in the Start and End Called Dunder or Majic Method
# [11] self Refer To The Current Instance Created From The Class And Must Be First Param
# [12] self Can Be Named Anything 
# [13] In Python You Don't Need To Call new() keyword To Create Object
#---------------------------------------------------------------------------------------

# Syntax 

# class Name:
        # Constrructor => Do Instantiation [ Create Instance From A Class ]
        # Each Instance Is Separate Object
        # def __init__(self, other_data)
               # Body Of Function
               
               
class member:
    def __init__(self):
        print("A New Member Has Been Added")


member_one = member()        
member_two = member()        
member_three = member()        

print(dir(member.__class__))                    