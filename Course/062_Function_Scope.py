#----------------------------------------------
#--  Function Scope ------
#----------------------------------------------

x = 1 # Global Scope

def hello():
    x = 3 
    print(f"this x from Function scope {x}")

def say():
    
    global x  # دا بيخليه كدا يسمع ع الكل 
    
    x = 10
    
    print(f"this x from Function Scope But Global {x}")
    
def df():
    print(f"This x after we use the global x in the say Function {x}")    

    
    
print(x)  # 1
hello()    # this x from Function scope 3  
say()    # this x from Function Scope But Global 10 
df()   # This x after we use the global x in the say Function 10