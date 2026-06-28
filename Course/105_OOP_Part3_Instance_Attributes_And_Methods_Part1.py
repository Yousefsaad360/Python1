#---------------------------------------------
#-- Object Oriented Programming => Instance Attributes And Methods
#---------------------------------------------
# Self: Point To Instance Created From Class
# Instance Attributes: Instance Attributes Defined The Constructor
#-----------------------------------------------------------------
# Instance Methods: Take Self Parameter Which Point To Instance Created From Class
# Instance Methods: Can Have More Than One Parameter Like Any Function
# Instance Methods: Can Freely Access Attributes And Methods On The Same Object
# Instance Methods: Can Access The Class Itself
#-----------------------------------------------------------------

class Member:
    def __init__(self,first_name,second_name,last_name):
        self.fname = first_name
        self.mname = second_name
        self.lname = last_name

member_one = Member("Yousef","Said","Elsayed")      
member_two = Member("Fathy","Said","Elsayed")      
member_three = Member("Hanaa","Said","Elsayed")    

print(member_one.fname , member_one.mname , member_one.lname)  
print(member_two.fname , member_one.mname)  
print(member_three.fname)  
        
        