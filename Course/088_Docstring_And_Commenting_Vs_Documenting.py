#--------------------------------------------
#-- Doc String & Commenting vs Documenting --
#--------------------------------------------
# [1] Documentation String For Class , Module or Function
# [2] Can Be Accessed From The Help and Doc Attributes
# [3] Made For Understanding The Functionality Of The Complex Code
# [4] There'S One Line and Multiple Line Doc Strings
#------------------------------------------------------------------

def yousef_Function(name):
    ''' Hello From 
    Yousef Function'''
   
    print(f"Hello {name} From Yousef Function")
    
    
yousef_Function("Ahmed")  
print(dir(yousef_Function))  
print('#' * 50)

print(yousef_Function.__doc__)

help(yousef_Function)