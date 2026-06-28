#--------------------------------
#--- Function => lambda --
#-- Anonymous Function ---  
#--------------------------------
# [1] It Has No Name
# [2] You Can Call It Inline Without Defining It
# [3] You Can Use It In Return Data From Another Function
# [4] Lambda Used For Simple Functions and Def Handle The Large Tasks
# [5] Lambda is One Single Expression not Block of code
# [6] Lambda Type is Function
#---------------------------------------------------------------------

def say_hallo(name , age ) : return f"Hello {name} Your age is {age}"

#lambda
hello = lambda name , age : f"Hello {name} Your age is {age}"

print(say_hallo("Yousef" , 24))

print(hello("Yousef" , 24)) 



