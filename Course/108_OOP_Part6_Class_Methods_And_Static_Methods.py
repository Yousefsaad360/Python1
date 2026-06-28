#-----------------------------------------------------
#-- Object Oriented Programming => Static Method--
#----------------------------------------------------
# Class Methods:
# - Marked With @classmethod Decorator To Flag It as Class Method
# - It Take Cls Parameter Not Self To Point To The Class not The Instance
# - It Dosen't Requore Creation Of A Class Instance
# - Used When You Want To do Something With The Class Itself
#      Static Method:
# - It Takes No Parameters
# - Its Bound To The Class Not Instance
# - Used When Doing Something Doesn't Have Access To Object Or Class But Related To Class
#------------------------------------------------------------------------------------------


class Member:
    not_allowed_names= ["shit","hell","fuck"]
    users_count = 0 
    
    def __init__(self,f_name,m_name,l_name,gender):
        self.f_name = f_name
        self.m_name = m_name
        self.l_name = l_name
        self.gender = gender
        Member.users_count += 1 
    def full_name(self):
        if self.f_name in Member.not_allowed_names:
            raise ValueError("Not Allowed Name!")
        else:
            return f"{self.f_name} {self.m_name} {self.l_name}"
    
    def get_type(self):
        if self.gender == "Male":
            return f"Hello Mr {self.f_name}"
        elif self.gender == "Female":
            return f"Hello Miss {self.f_name}"
        else:
            return f"Hello {self.f_name}"
    
    def get_All_Data(self):
        return f"{self.get_type()} Your Full Name Is => {self.full_name()}"    
    
    def del_user(self):
        Member.users_count -= 1
        return f"User {self.f_name} Deleted "
    @classmethod
    def show_users(cls):
        print(f"We Have {cls.users_count} Users IN our System")
         
    @staticmethod
    def say_hello():
        print("Hello From Static Method")
     
            
print(Member.users_count) # 0
member_one = Member("Yousef","Said","Elsayed","Male")            
member_two = Member("Fathy","Said","Elsayed","Male")            
member_three = Member("Hanna","Said","Elsayed","Female")            
member_four = Member("shit","hell","dd","dd")  
print(Member.users_count) # 4
print(member_four.del_user()) 
print(Member.users_count) # 3

Member.show_users() #     We Have 3 Users IN our System
Member.say_hello()
print('#' * 40)

print(member_one.full_name())       # Yousef Said Elsayed    
print(Member.full_name(member_one)) #Yousef Said Elsayed
print(member_three.get_All_Data()) # Hello Miss Hanna Your Full Name Is => Hanna Said Elsayed

print('#' * 40)
