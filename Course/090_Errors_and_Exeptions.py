#----------------------------------------
#-- Errors And Exeptions Raising --------
#----------------------------------------

# [1] Exceptions Is A Runtime Error Reporting Mechanism
# [2] Exceptions Gives You The Message To Understand The Problem
# [3] Traceback Gives You The Line To Look For The Code in This Line
# [4] Exceptions Have Types (SyntaxError , IndexError , KeyError ,ValueError , Etc....)
# [5] Exceptions List https://docs.python.org/3/tutorial/errors.html
# [6] raise Keyword Used To Raise Your Own Exceptions
#---------------------------------------------------------------------------------------

# Ex 1

x = -10 

if x < 0 :
    # print(f"The Value {x} is less Than Zero Please input More Than Zero")
    raise Exception(f"The Value {x} is less Than Zero Please input Value More Than Zero")
else :
    print(f"The number {x} is Ok")
    
    
print("After If Condition")

# Ex 2


i = "Yousef"

if i != int :
    raise ValueError("Integers Only")         

