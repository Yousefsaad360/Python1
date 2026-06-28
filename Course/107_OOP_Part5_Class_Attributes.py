#-----------------------------------------------------
#-- Object Oriented Programming => Class Attributes--
#----------------------------------------------------
# Class Attributes: Attributes Defined Outside The Constructor
#----------------------------------------------------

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
    not_Allowed_Names = ["shit","hell","fuck"]
    users_num = 0
    def __init__(self,first_name,second_name,last_name,gender):
        self.fname = first_name
        self.mname = second_name
        self.lname = last_name
        self.gender = gender
        Member.users_num += 1
    def full_name(self):
        if self.fname in Member.not_Allowed_Names:
            raise ValueError("Name Not Allowed!")
        else:
            return f"{self.fname} {self.mname} {self.lname}"
    def say_hello(self):
        if self.gender == "Male":
            return f"Hello Mr {self.fname}"
        elif self.gender == "Female":
            return f"Hello Miss {self.fname}"
        else :
            return f"Hello{self.fname}"
    def get_All_Data(self):
        return f"{self.say_hello()} Your Full Name is {self.full_name()}"    
    
    def del_user(self):
        Member.users_num -=1
        return f"{self.fname} Deleted"
    
print(Member.users_num)    
member_one = Member("Yousef","Said","Elsayed" ,"Male")      
member_two = Member("Fathy","Said","Elsayed","Male")      
member_three = Member("Hanaa","Said","Elsayed","Female")    
member_four = Member("shit","hell","ss","dd")
print(Member.users_num)    
print(member_four.del_user())
print(Member.users_num)    

# print(member_one.fname , member_one.mname , member_one.lname)  
# print(member_two.fname , member_one.mname)  
# print(member_three.fname)  
        
# print(member_one.full_name())
# print(member_one.say_hello())
# print(member_three.say_hello())
# print(member_one.get_All_Data())
# print(member_three.get_All_Data())

# print(dir(Member))

# print(member_four.full_name()) ==> Error
