#------------------------------------------------
#--        Exceptions Handling         --
#--  Try | Except  | Else | Finally    --
#------------------------------------------------

# try       ==> Try The Code and Test ERRORS 
# except    ==> Handle The Errors If it's Found
# else      ==> If There is No Error
# finally   ==> What Ever Happens it Runs

#------------------------------------------------

try : 
    int(input("Enter Your Age :"))
    
except :
    print("Please Enter an Integer")
    
else : 
    print("This print From Else")
finally :
    print("This Will printing However Occur Error or Not")            
    
    
print('#' * 50)
try :
    # print(10/0)
    # print(int("Hello"))
    print(x)
except ZeroDivisionError :
    print(" Please You Can't Divide to 0 ")
    
except ValueError :
    print("Please Enter an Integer!")    
    
except NameError :
    print("Please Enter The Identifier")   
    
except  :
    print("Error Happens")        