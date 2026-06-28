#--------------------------------------------------
#--- Modules => Built In Modules ---
#-----------------------------------

# [1] Module Is A File Contain A set of Functions
# [2] You Can Import Module in Your App To Help You
# [3] You Can Import Multiple Modules
# [4] You Can Create Your Own Modules
# [5] Modules Save Your Time
#-----------------------------------------------------

# Import Main Module 


import random 

# Show All Function inside Module
print(dir(random))

print('#' * 60)

print(f"This is A Random Float Number : {random.random()}")

print(f"This is A Randon Integer Number : {random.randint(10 , 100)}")

# ممكن نعمل امبورت للفانكشنز معينه من الموديل من غير منستدعيها كلها 

# from random import random , randint 
# from random import *        => All Function in this Module

