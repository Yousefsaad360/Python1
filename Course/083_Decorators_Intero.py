#--------------------------------------
#--- Decorators => Intro ---
#--------------------------------------

# [1] Sometimes Called Meta Programming 
# [2] Everything in Python is Object even Function
# [3] Decorator Take A Function and Add Some Functionality and Return It
# [4] Decorator Wrap Other Function wrap Other Function and Enhance Their Behavior
# [5] Decorator is Hugher Order Function (Function Accept Function As Parameter)
#-----------------------------------------------------------------------------------

def myDecortor(func):  # Decorator
    def nestedfunc(): # Any Name it just for Docration
        
        print("Before The Function") # Message from Decorator
        
        func()          # Excute Function
        
        print("After The Function ") # Message from Decorator
    
    return nestedfunc   # Return All Data  
    


@myDecortor
def sayHello():
    print("Hello to Everyone")   
    
@myDecortor   #to work the Decorators    
def sayGoodBye():
    print("Good Bye To Every One")    
    
sayHello() 
   
print('#' * 50) 

sayGoodBye()    