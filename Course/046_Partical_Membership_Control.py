#------------------------------------
#--- Partical Membership Control ----
#------------------------------------

# List of Admins 

admins = ["Yousef" , "Ahmed" , "Kamal" , "Majed" , "Aml" ,"Malak" ,"Saad"]

# The Name 

name = input("Please Enter Your Name To Check You are Admin or not").capitalize().strip()

# check if the name in admin or not and update or delete the name as you like 

if name in admins : 
    print(f"Welcome Back {name} You Are Admin")
    status = input("Please Enter What did You need (Update or Delete) ?").capitalize().strip()
    if status == "Update" or status == "U" :
        newName = input("Please Enter the New Name").capitalize().strip()
        admins[admins.index(name)] = newName 
        print("The Name Updated")
        print(admins)
    elif status == "Delete" or status == "D" :
        admins.remove(name)
        print("The Name Deleted!")
        print(admins)
else :
    addName = input("You aren't in the admin list! Do You Need To be Added (Y,N)?").capitalize().strip()
    if addName == "Yes" or addName == "Y" :
        admins.append(name)
        print("You Are Added Succefully")
        print(admins)         
    elif addName == "No" or addName == "N" :
        print("You Are Not Added Thanks!")
    else: 
        print("Please Add a Vaild Value!")    