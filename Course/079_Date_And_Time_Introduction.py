#----------------------------------------
# --- Date and Time => Introduction -----
#----------------------------------------

import datetime 



print(datetime.datetime.now())   #   ====>  the curreent date 
print('#' * 50)
print(datetime.datetime.now().year) #  ====> The Current date Year
print(datetime.datetime.now().month) #  ====> The Current date month
print(datetime.datetime.now().day) #  ====> The Current date day
print('#' * 50)
print(datetime.datetime.min) # ====> the start time 
print(datetime.datetime.max) # ====> the end time  
print('#' * 50)
print(datetime.datetime.now().time())  # the current time
print(datetime.datetime.now().time().hour)  # the current hour
print(datetime.datetime.now().time().minute)  # the current minute
print(datetime.datetime.now().time().second)  # the current second
print('#' * 50)
print(datetime.time.min) # start of the time
print(datetime.time.max) # End of the time
print('#' * 50)
print(datetime.datetime(2001,8,8)) # Specific date
print(datetime.datetime(2001,8,8,5,10,44,3400)) # Specific date
print('#' * 50)

# to calc how much i live with days

myBirthDate = datetime.datetime(2001,8,8)
theDateNow = datetime.datetime.now()
 
print(f"This is my Birthdate => {myBirthDate} " , end="") 
print(f"This is the Date Now => {theDateNow}") 

print(f"I lived for => {(theDateNow - myBirthDate).days} Days")



# print(dir(datetime))

# print(dir(datetime.datetime))

