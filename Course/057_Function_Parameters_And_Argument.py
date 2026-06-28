#----------------------------------
#--- Function Parameters and Argument
#-------------------------------------





a,b,c = "Yousef" , "Said" , "Elsayed"

# def                            ====> Function Keyword [Define]
# say_hello()                    ====> Function Name 
# name                           ====> Parameter
# print(f"Hello {name}")         ====> Task to do 
# say_hello("Kamel")             ====> Kamel is Argument    



def say_hello(name) :
    print(f"Hello {name}") 
    
    
say_hello("Kamel")    
say_hello(a)    
say_hello(b)    
say_hello(c)    
       
print('#' * 50)



def addation(num1 , num2):
    if type(num1) != int or type(num2) != int :
        print("Please Integer only is Allowed")
    else:
        print(num1 + num2)
        
        
        
addation("Yousef" , 200)   #Please Integer only is Allowed      
addation(200 , "Yousef")   #Please Integer only is Allowed     
addation(200 , 300)        # 500  

print('#' * 50)


def full_name(f,m,l):
    
    print(f"{f.capitalize().strip()} {m.capitalize():.1s} {l.capitalize()}")
    
    
    
    
full_name(a,b,c)    
        
            